"""
Paths for the Product Service
"""
from flask import jsonify, request, url_for, abort, make_response
from service.common import status  # HTTP Status Codes
from service.models import Product, Category
from service import app


######################################################################
# GET INDEX - Return HTML page
######################################################################
@app.route("/")
def index():
    """Root URL response - returns the admin UI"""
    return app.send_static_file("index.html")


######################################################################
# HEALTH CHECK
######################################################################
@app.route("/health")
def health():
    """Health Status"""
    return jsonify(message="OK"), status.HTTP_200_OK


######################################################################
# CREATE A PRODUCT
######################################################################
@app.route("/products", methods=["POST"])
def create_product():
    """
    Create a Product
    """
    app.logger.info("Request to create a product")
    check_content_type("application/json")
    product = Product()
    product.deserialize(request.get_json())
    product.create()
    location_url = url_for("get_product", product_id=product.id, _external=True)
    return (
        jsonify(product.serialize()),
        status.HTTP_201_CREATED,
        {"Location": location_url},
    )


######################################################################
# READ A PRODUCT
######################################################################
@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    """
    Read a product
    """
    product = Product.find(product_id)
    if not product:
        abort(status.HTTP_404_NOT_FOUND, f"Product with id '{product_id}' was not found.")
    return jsonify(product.serialize()), status.HTTP_200_OK


######################################################################
# UPDATE A PRODUCT
######################################################################
@app.route("/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    """
    Update a Product
    Allows partial update - only provided fields are updated
    """
    check_content_type("application/json")
    product = Product.find(product_id)
    if not product:
        abort(status.HTTP_404_NOT_FOUND, f"Product with id '{product_id}' was not found.")

    data = request.get_json()
    product.deserialize(data, partial=True)  # <-- KEY FIX: allow partial update
    product.id = product_id
    product.update()
    return jsonify(product.serialize()), status.HTTP_200_OK


######################################################################
# DELETE A PRODUCT
######################################################################
@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    """
    Delete a Product
    """
    product = Product.find(product_id)
    if product:
        product.delete()
    return "", status.HTTP_204_NO_CONTENT


######################################################################
# LIST ALL PRODUCTS
######################################################################
@app.route("/products", methods=["GET"])
def list_products():
    """
    List Products with optional filters
    """
    name = request.args.get("name")
    category = request.args.get("category")
    available = request.args.get("available")

    products = Product.all()

    if name:
        products = Product.find_by_name(name)
    if category:
        try:
            category_enum = Category[category.upper()]
            products = Product.find_by_category(category_enum)
        except KeyError:
            products = []
    if available is not None:
        available_bool = available.lower() in ["true", "yes", "1", "on"]
        products = Product.find_by_availability(available_bool)

    results = [product.serialize() for product in products]
    return jsonify(results), status.HTTP_200_OK


######################################################################
# UTILITY FUNCTION
######################################################################
def check_content_type(content_type):
    """Checks that the media type is correct"""
    if request.headers.get("Content-Type") != content_type:
        app.logger.error("Invalid Content-Type: %s", request.headers.get("Content-Type"))
        abort(
            status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            f"Content-Type must be {content_type}",
        )
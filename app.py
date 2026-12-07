from flask import Flask, render_template_string
import sqlite3

app = Flask(__name__)

def get_container(container_id):
    connection = sqlite3.connect("shipping.db")
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM containers WHERE container_id = ?",
        (container_id,)
    )

    container = cursor.fetchone()
    connection.close()

    return container


@app.route("/container/<container_id>")
def container_page(container_id):

    container = get_container(container_id)

    if container is None:
        return "Container not found!", 404

    html = """
    <h1>Smart Shipping Container</h1>

    <h2>Container Details</h2>

    <p>Container ID: {{ container['container_id'] }}</p>
    <p>Product: {{ container['product'] }}</p>
    <p>Quantity: {{ container['quantity'] }}</p>
    <p>Quality: {{ container['quality'] }}</p>
    <p>Origin: {{ container['origin'] }}</p>
    <p>Destination: {{ container['destination'] }}</p>
    <p>Status: {{ container['status'] }}</p>
    """

    return render_template_string(html, container=container)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
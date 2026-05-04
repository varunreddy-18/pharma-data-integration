"""API routes for pharmacy data integration"""
import sys
from pathlib import Path

# Add parent directories to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from flask import Flask, jsonify, request
from app.config.db_config import get_connection
from app.utils.logger import get_logger

logger = get_logger(__name__)

app = Flask(__name__)


# Root route - API documentation
@app.route("/", methods=["GET"])
def index():
    """API documentation and available endpoints"""
    return jsonify({
        "status": "Pharmacy Sales Integration API",
        "version": "1.0.0",
        "endpoints": {
            "/api/health": "Health check - GET",
            "/api/top-products": "Top 5 best-selling products by revenue - GET",
            "/api/sales-by-city": "Total sales revenue grouped by city - GET",
            "/api/monthly-sales": "Monthly sales trend - GET"
        }
    })


# Favicon route - prevents 404 errors
@app.route("/favicon.ico", methods=["GET"])
def favicon():
    """Favicon endpoint - returns 204 No Content"""
    return "", 204


# 🔹 Top Products
@app.route("/api/top-products", methods=["GET"])
def top_products():
    """Get top 5 best-selling products by revenue"""
    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        SELECT m.product_name, SUM(s.total_sales) as revenue
        FROM sales s
        JOIN medicines m ON s.medicine_id = m.medicine_id
        GROUP BY m.product_name
        ORDER BY revenue DESC
        LIMIT 5
        """

        cursor.execute(query)
        results = cursor.fetchall()

        data = [{"product": r[0], "revenue": float(r[1])} for r in results]

        cursor.close()
        conn.close()

        return jsonify(data)
    except Exception as e:
        logger.error(f"Error in top_products: {str(e)}")
        return jsonify({"error": str(e)}), 500


# 🔹 Sales by City
@app.route("/api/sales-by-city", methods=["GET"])
def sales_by_city():
    """Get total sales revenue grouped by city"""
    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        SELECT c.city, SUM(s.total_sales) as revenue
        FROM sales s
        JOIN customers c ON s.customer_id = c.customer_id
        GROUP BY c.city
        ORDER BY revenue DESC
        """

        cursor.execute(query)
        results = cursor.fetchall()

        data = [{"city": r[0], "revenue": float(r[1])} for r in results]

        cursor.close()
        conn.close()

        return jsonify(data)
    except Exception as e:
        logger.error(f"Error in sales_by_city: {str(e)}")
        return jsonify({"error": str(e)}), 500


# 🔹 Monthly Sales
@app.route("/api/monthly-sales", methods=["GET"])
def monthly_sales():
    """Get monthly sales trend"""
    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        SELECT DATE_FORMAT(sale_date, '%Y-%m') as month,
               SUM(total_sales) as revenue
        FROM sales
        GROUP BY DATE_FORMAT(sale_date, '%Y-%m')
        ORDER BY month
        """

        cursor.execute(query)
        results = cursor.fetchall()

        data = [{"month": r[0], "revenue": float(r[1])} for r in results]

        cursor.close()
        conn.close()

        return jsonify(data)
    except Exception as e:
        logger.error(f"Error in monthly_sales: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route("/api/health", methods=["GET"])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "pharmacy-data-integration"})


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({"error": "Internal server error"}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
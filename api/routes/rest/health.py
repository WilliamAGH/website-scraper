from flask import Blueprint, Response, jsonify

router = Blueprint('health', __name__)

@router.route('/health', methods=['GET'])
def health_check() -> Response:
    """Return the health status and version as a JSON response."""
    return jsonify({
        "status": "healthy",
        "version": "1.0.0"
    })
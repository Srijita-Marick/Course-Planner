from flask import Blueprint, render_template, jsonify, request
errors = Blueprint('errors', __name__)

@errors.app_errorhandler(400)
def error_400(error):
    if request.path.startswith('/api/'):
        return jsonify({'error': 'Bad request'}), 400
    return render_template('errors/400.html'), 400

@errors.app_errorhandler(401)
def error_401(error):
    if request.path.startswith('/api/'):
        return jsonify({'error': 'Unauthorized - please login'}), 401
    return render_template('errors/401.html'), 401

@errors.app_errorhandler(404)
def error_404(error):
    if request.path.startswith('/api/'):
        return jsonify({'error': 'Resource not found'}), 404
    return render_template('errors/404.html'), 404

@errors.app_errorhandler(500)
def error_500(error):
    if request.path.startswith('/api/'):
        return jsonify({'error': 'Internal server error'}), 500
    return render_template('errors/500.html'), 500
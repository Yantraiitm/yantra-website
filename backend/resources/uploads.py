from pathlib import Path
from uuid import uuid4

from flask import Blueprint, current_app, jsonify, request
from flask_security import auth_required, roles_accepted
from werkzeug.utils import secure_filename

from services.supabase_storage import StorageConfigurationError, StorageRequestError, upload_bytes

uploads_bp = Blueprint('uploads', __name__)
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png'}

@uploads_bp.post('')
@auth_required()
@roles_accepted('admin', 'editor')
def upload():
    uploaded = request.files.get('file')
    if not uploaded or not uploaded.filename:
        return jsonify({'error': 'Choose a JPG or PNG image.'}), 400

    original_name = secure_filename(uploaded.filename)
    extension = Path(original_name).suffix.lower().lstrip('.')
    if extension not in ALLOWED_EXTENSIONS:
        return jsonify({'error': 'Only JPG and PNG images are supported.'}), 400
    if uploaded.mimetype not in {'image/jpeg', 'image/png'}:
        return jsonify({'error': 'The uploaded file must be a JPG or PNG image.'}), 400
    signature = uploaded.stream.read(8)
    uploaded.stream.seek(0)
    valid_jpeg = signature.startswith(b'\xff\xd8\xff')
    valid_png = signature.startswith(b'\x89PNG\r\n\x1a\n')
    if not (valid_jpeg if extension in {'jpg', 'jpeg'} else valid_png):
        return jsonify({'error': 'The file contents do not match its image type.'}), 400

    filename = f'{uuid4().hex}.{extension}'
    try:
        image_url = upload_bytes(f'uploads/{filename}', uploaded.read(), uploaded.mimetype)
    except StorageConfigurationError as error:
        return jsonify({'error': str(error)}), 503
    except StorageRequestError:
        current_app.logger.exception('Supabase Storage upload failed')
        return jsonify({'error': 'Image upload failed. Please try again.'}), 502
    return jsonify({'image_url': image_url}), 201

from flask import Blueprint, jsonify, request, current_app
from datetime import datetime, date
import random


api_bp = Blueprint("api", __name__)


SERVICES = [
    {"id": 1, "name": "DJ Hizmeti (2 Saat)", "category": "Müzik & Sanatçı", "price": 5000},
    {"id": 2, "name": "Masa Süsleme (Romantik)", "category": "Dekorasyon & Süsleme", "price": 1500},
    {"id": 3, "name": "Catering (Kişi Başı)", "category": "Yemek & İkram", "price": 800},
]


@api_bp.route("/services", methods=["GET"])
def list_services():
    current_app.logger.debug("Listing services: %d items", len(SERVICES))
    return jsonify(SERVICES), 200


def _validate_booking_payload(payload: dict):
    if not isinstance(payload, dict):
        return False, {"error": "Geçersiz veri.", "details": {"body": "JSON gövdesi geçerli bir nesne olmalıdır."}}

    # service_ids: required, list (can be empty)
    service_ids = payload.get("service_ids")
    if service_ids is None or not isinstance(service_ids, list):
        return False, {"error": "Geçersiz veri.", "details": {"service_ids": "Zorunlu alandır ve liste olmalıdır."}}
    # optional: validate ids exist
    if any(not isinstance(sid, int) for sid in service_ids):
        return False, {"error": "Geçersiz veri.", "details": {"service_ids": "Tüm öğeler tamsayı olmalıdır."}}

    # event_date: required, YYYY-MM-DD, must be in the future (>= today optional). We'll require strictly future.
    event_date_str = payload.get("event_date")
    if not isinstance(event_date_str, str):
        return False, {"error": "Geçersiz veri.", "details": {"event_date": "Zorunlu alandır ve metin olmalıdır (YYYY-MM-DD)."}}
    try:
        parsed_date = datetime.strptime(event_date_str, "%Y-%m-%d").date()
    except Exception:
        return False, {"error": "Geçersiz veri.", "details": {"event_date": "Tarih formatı YYYY-MM-DD olmalıdır ve gelecek bir tarih olmalıdır."}}

    if parsed_date <= date.today():
        return False, {"error": "Geçersiz veri.", "details": {"event_date": "Gelecek bir tarih olmalıdır."}}

    # notes: optional
    notes = payload.get("notes")
    if notes is not None and not isinstance(notes, str):
        return False, {"error": "Geçersiz veri.", "details": {"notes": "Metin olmalıdır."}}

    return True, {"service_ids": service_ids, "event_date": event_date_str, "notes": notes}


@api_bp.route("/bookings", methods=["POST"])
def create_booking():
    payload = request.get_json(silent=True)
    current_app.logger.debug("Incoming booking payload: %s", payload)

    ok, result = _validate_booking_payload(payload)
    if not ok:
        current_app.logger.warning("Booking validation failed: %s", result)
        return jsonify(result), 400

    booking_id = random.randint(1000, 9999)
    response = {"message": "Rezervasyon talebiniz alındı.", "booking_id": booking_id}
    current_app.logger.info("Booking created with id %d for date %s", booking_id, result["event_date"]) 
    return jsonify(response), 201



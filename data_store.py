"""
Temporary in-memory storage.
No database is used. All records are cleared when the application closes.
"""

patients = []
appointments = []
medical_records = []

next_patient_id = 1001
next_appointment_id = 5001
next_record_id = 8001

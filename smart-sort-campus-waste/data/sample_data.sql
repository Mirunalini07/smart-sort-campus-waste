INSERT OR IGNORE INTO bins (code, location, category) VALUES
 ('LIB-WET-01','Library ground floor','wet'),
 ('LIB-DRY-01','Library ground floor','dry'),
 ('LIB-REC-01','Library ground floor','recyclable'),
 ('LIB-EWS-01','Library ground floor','ewaste'),
 ('CAN-WET-01','Canteen entrance','wet'),
 ('CAN-REC-01','Canteen entrance','recyclable'),
 ('LAB-EWS-01','Computer lab corridor','ewaste');
INSERT INTO reports (bin_code, status, note, created_at) VALUES
 ('CAN-WET-01','overflowing','Full by lunch','2026-10-20 13:10:00'),
 ('LIB-REC-01','wrong_waste','Food wrappers inside','2026-10-21 10:05:00'),
 ('LAB-EWS-01','damaged_label','QR torn','2026-10-22 09:30:00'),
 ('LIB-DRY-01','ok','','2026-10-23 08:45:00');
INSERT INTO waste_logs (bin_code, weight_kg, created_at) VALUES
 ('LIB-WET-01',4.2,'2026-10-20 17:00:00'),
 ('CAN-WET-01',11.5,'2026-10-20 17:00:00'),
 ('LIB-REC-01',3.1,'2026-10-21 17:00:00'),
 ('LIB-DRY-01',2.4,'2026-10-21 17:00:00'),
 ('LAB-EWS-01',0.8,'2026-10-22 17:00:00');

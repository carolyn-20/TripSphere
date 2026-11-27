INSERT INTO properties(name,city,country,address,description,rating,amenities,image_url) VALUES
('The Garden Residency','Bengaluru','India','MG Road, Bengaluru','A modern city stay close to shopping and dining.',4.7,ARRAY['Wi-Fi','Breakfast','Pool','Parking'],'https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=1200&q=80'),
('Marina Bay Suites','Chennai','India','OMR, Chennai','Comfortable rooms with coastal-inspired design.',4.5,ARRAY['Wi-Fi','Restaurant','Gym'],'https://images.unsplash.com/photo-1564501049412-61c2a3083791?auto=format&fit=crop&w=1200&q=80'),
('Hillview Retreat','Ooty','India','Coonoor Road, Ooty','A peaceful hill getaway with scenic views.',4.8,ARRAY['Wi-Fi','Breakfast','Garden'],'https://images.unsplash.com/photo-1571896349842-33c89424de2d?auto=format&fit=crop&w=1200&q=80') ON CONFLICT DO NOTHING;
INSERT INTO room_types(property_id,name,description,capacity,base_price,total_rooms,amenities)
SELECT id,'Deluxe King','Spacious room with king bed',2,3200,8,ARRAY['King bed','Wi-Fi','Air conditioning'] FROM properties WHERE name='The Garden Residency';
INSERT INTO room_types(property_id,name,description,capacity,base_price,total_rooms,amenities)
SELECT id,'Family Suite','Suite with additional living space',4,5400,4,ARRAY['2 beds','Wi-Fi','Living room'] FROM properties WHERE name='The Garden Residency';
INSERT INTO room_types(property_id,name,description,capacity,base_price,total_rooms,amenities)
SELECT id,'Ocean Comfort','Comfort room with city views',2,2800,10,ARRAY['Queen bed','Wi-Fi'] FROM properties WHERE name='Marina Bay Suites';
INSERT INTO room_types(property_id,name,description,capacity,base_price,total_rooms,amenities)
SELECT id,'Mountain View','Room overlooking the hills',2,4100,6,ARRAY['View','Wi-Fi','Breakfast'] FROM properties WHERE name='Hillview Retreat';

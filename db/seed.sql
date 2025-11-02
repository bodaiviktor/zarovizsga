-- Példa hallgatók
INSERT INTO students (neptun, first_name, last_name, program, email) VALUES
('ABC123','Kovács','Anna','Informatika','anna.kovacs@example.com'),
('DEF456','Nagy','Béla','Gépészet','bela.nagy@example.com'),
('GHI789','Szabó','Csilla','Közgazdaság','csilla.szabo@example.com');

-- Példa tárgyak és tételek
INSERT INTO subjects (code, name, instructor) VALUES
('INFZ01','Záróvizsga - Informatika I','Dr. Péter'),
('GEPZ01','Záróvizsga - Gépészet I','Dr. Gábor');

INSERT INTO tickets (subject_id, title, description, ord) VALUES
(1,'Tétel 1 - Algoritmusok','Kivonat az algoritmusokról',1),
(1,'Tétel 2 - Adatbázisok','Relációs modellek',2),
(2,'Tétel 1 - Hőtan','Alapfogalmak',1);

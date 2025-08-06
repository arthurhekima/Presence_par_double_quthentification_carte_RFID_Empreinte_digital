CREATE DATABASE IF NOT EXISTS presencekat_db;
USE presencekat_db;

CREATE TABLE utilisateurs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    prenom VARCHAR(100),
    nom VARCHAR(100),
    telephone VARCHAR(20),
    rfid VARCHAR(100),
    empreinte_id VARCHAR(50)
);

CREATE TABLE presences (
    id INT AUTO_INCREMENT PRIMARY KEY,
    utilisateur_id INT,
    date DATE,
    heure_entree DATETIME,
    heure_sortie DATETIME,
    FOREIGN KEY (utilisateur_id) REFERENCES utilisateurs(id)
);


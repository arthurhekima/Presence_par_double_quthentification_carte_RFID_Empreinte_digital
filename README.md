code arduino
#include <Adafruit_Fingerprint.h>
#include <SoftwareSerial.h>
#include <SPI.h>
#include <MFRC522.h>

#define RST_PIN 9
#define SS_PIN 10

SoftwareSerial fingerSerial(2, 3); // RX, TX pour le capteur d'empreinte
Adafruit_Fingerprint finger(&fingerSerial);
MFRC522 mfrc522(SS_PIN, RST_PIN);  // Instance du lecteur RFID

void setup() {
  Serial.begin(9600);
  SPI.begin();
  mfrc522.PCD_Init();

  finger.begin(57600);
  if (finger.verifyPassword()) {
    Serial.println("FINGER:Capteur détecté");
  } else {
    Serial.println("FINGER:Erreur capteur");
  }
}

void loop() {
  // Vérifier RFID
  if (mfrc522.PICC_IsNewCardPresent() && mfrc522.PICC_ReadCardSerial()) {
    String uid = "";
    for (byte i = 0; i < mfrc522.uid.size; i++) {
      uid += String(mfrc522.uid.uidByte[i], HEX);
    }
    uid.toUpperCase();
    Serial.print("RFID:");
    Serial.println(uid);
    delay(2000);  // anti-repétition
    mfrc522.PICC_HaltA();
  }

  // Vérifier Empreinte
  if (finger.getImage() == FINGERPRINT_OK) {
    if (finger.image2Tz() == FINGERPRINT_OK) {
      if (finger.fingerFastSearch() == FINGERPRINT_OK) {
        int id = finger.fingerID;
        Serial.print("FINGER:");
        Serial.println(id);
        delay(2000);
      } else {
        Serial.println("FINGER:Non reconnue");
        delay(1000);
      }



      
    }
  }
}



base de donnee avec mysql   le fichier sql est dans le fichier en telecharger

avant d'utiliser la carte arduino voir le branchement du lectteur RFID et de l'empreinte digital

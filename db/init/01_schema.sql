DROP TABLE IF EXISTS setztvoraus;
DROP TABLE IF EXISTS Zeugnis;
DROP TABLE IF EXISTS Ressource;
DROP TABLE IF EXISTS Lektion;
DROP TABLE IF EXISTS meldetsichan;
DROP TABLE IF EXISTS verwaltet;
DROP TABLE IF EXISTS Student;
DROP TABLE IF EXISTS Lehrer;
DROP TABLE IF EXISTS Kurs;
DROP TABLE IF EXISTS Benutzer;

CREATE TABLE Benutzer (
    UserID   INT PRIMARY KEY,
    Name     VARCHAR(100) NOT NULL,
    `Alter`  INT,
    EMail    VARCHAR(255) NOT NULL UNIQUE,
    Passwort VARCHAR(255) NOT NULL
);

CREATE TABLE Lehrer (
    LehrerID      INT PRIMARY KEY,
    Fachgebiet    VARCHAR(100) NOT NULL,
    Qualifikation VARCHAR(100),
    CONSTRAINT fk_Lehrer_Benutzer FOREIGN KEY (LehrerID) REFERENCES Benutzer(UserID)
);

CREATE TABLE Student (
    StudentenID      INT PRIMARY KEY,
    Studienstatus    VARCHAR(50) NOT NULL,
    Einschreibedatum DATE NOT NULL,
    CONSTRAINT fk_Student_Benutzer FOREIGN KEY (StudentenID) REFERENCES Benutzer(UserID)
);

CREATE TABLE Kurs (
    KursID    INT PRIMARY KEY,
    Titel     VARCHAR(150) NOT NULL,
    Kategorie VARCHAR(100)
);

CREATE TABLE verwaltet (
    LehrerID INT NOT NULL,
    KursID   INT NOT NULL,
    PRIMARY KEY (LehrerID, KursID),
    CONSTRAINT fk_verwaltet_Lehrer FOREIGN KEY (LehrerID) REFERENCES Lehrer(LehrerID),
    CONSTRAINT fk_verwaltet_Kurs   FOREIGN KEY (KursID)   REFERENCES Kurs(KursID)
);

CREATE TABLE meldetsichan (
    StudentenID INT NOT NULL,
    KursID      INT NOT NULL,
    PRIMARY KEY (StudentenID, KursID),
    CONSTRAINT fk_meldetsichan_Student FOREIGN KEY (StudentenID) REFERENCES Student(StudentenID),
    CONSTRAINT fk_meldetsichan_Kurs    FOREIGN KEY (KursID)      REFERENCES Kurs(KursID)
);

CREATE TABLE Lektion (
    LektionNummer INT          NOT NULL,
    Titel         VARCHAR(150) NOT NULL,
    KursID        INT          NOT NULL,
    PRIMARY KEY (LektionNummer, KursID),
    CONSTRAINT fk_Lektion_Kurs FOREIGN KEY (KursID) REFERENCES Kurs(KursID)
);

CREATE TABLE Ressource (
    RessourcenID  INT PRIMARY KEY,
    Dateiname     VARCHAR(255) NOT NULL,
    Dateityp      VARCHAR(50),
    Uploaddatum   DATE,
    Dateigroesse  INT,
    LektionNummer INT NOT NULL,
    KursID        INT NOT NULL,
    CONSTRAINT fk_Ressource_Lektion
        FOREIGN KEY (LektionNummer, KursID) REFERENCES Lektion(LektionNummer, KursID)
);

CREATE TABLE Zeugnis (
    ZeugnisID      INT          PRIMARY KEY,
    Abschlussdatum DATE         NOT NULL,
    Note           VARCHAR(5),
    StudentenID    INT          NOT NULL,
    KursID         INT          NOT NULL,
    CONSTRAINT fk_Zeugnis_Student FOREIGN KEY (StudentenID) REFERENCES Student(StudentenID),
    CONSTRAINT fk_Zeugnis_Kurs    FOREIGN KEY (KursID)      REFERENCES Kurs(KursID)
);

CREATE TABLE setztvoraus (
    KursID              INT NOT NULL,
    VoraussetzungKursID INT NOT NULL,
    PRIMARY KEY (KursID, VoraussetzungKursID),
    CONSTRAINT fk_setztvoraus_Kurs
        FOREIGN KEY (KursID) REFERENCES Kurs(KursID),
    CONSTRAINT fk_setztvoraus_Voraussetzung
        FOREIGN KEY (VoraussetzungKursID) REFERENCES Kurs(KursID)
);

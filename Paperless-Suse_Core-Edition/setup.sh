#!/bin/bash

# Farben für den Gold-Glass Look
GOLD='\033[0;33m'
NC='\033[0m' # No Color

echo -e "${GOLD}🚀 Paperless-Suse/Core-Edition: Initialisierung...${NC}"

# Ordner erstellen, die für Paperless nötig sind
echo "📁 Erstelle Verzeichnisstruktur..."
mkdir -p data media export consume

# Berechtigungen setzen (openSUSE Standard für Docker)
chmod -R 775 data media export consume

echo -e "${GOLD}✅ Ordner sind bereit.${NC}"
echo "-------------------------------------------------------"
echo "Nächste Schritte:"
echo "1. Passe die Passwörter in der docker-compose.yml an."
echo "2. Starte das System mit: docker-compose up -d"
echo "-------------------------------------------------------"

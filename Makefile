PYTHON ?= python3

RAW_DIR := .cache
OUT_DIR := .
SCHEMA_URL := https://cwe.mitre.org/data/xsd/cwe_schema_latest.xsd
CATALOG_URL := https://cwe.mitre.org/data/xml/cwec_latest.xml.zip
SCHEMA_FILE := $(RAW_DIR)/cwe_schema_latest.xsd
CATALOG_FILE := $(RAW_DIR)/cwec_latest.xml.zip

.PHONY: all download parse clean

all: parse

download: | $(RAW_DIR)
	curl -fL $(SCHEMA_URL) -o $(SCHEMA_FILE)
	curl -fL $(CATALOG_URL) -o $(CATALOG_FILE)

parse: download
	$(PYTHON) src/parse_cwe.py --schema $(SCHEMA_FILE) --catalog $(CATALOG_FILE) --out $(OUT_DIR)

$(RAW_DIR):
	mkdir -p $(RAW_DIR)

clean:
	rm -rf categories views weaknesses references data/generated data/raw

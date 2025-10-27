# Internationalization Greeting Demo

A simple demonstration of internationalization (i18n) with support for multiple languages.

## Supported Languages

- English (en)
- Chinese (zh)

## Usage

Run with default language (English):
```bash
python greet.py
```

Run with Chinese:
```bash
LANG=zh_CN python greet.py
```

## Features

The greeting assistant will:
- Greet you in the selected language
- Welcome you
- Ask "Who are you?"
- Introduce itself
- Say nice to meet you
- Say goodbye

## Project Structure

- `greet.py` - Main greeting application
- `locales/` - Translation files for different languages
  - `en.json` - English translations
  - `zh.json` - Chinese translations

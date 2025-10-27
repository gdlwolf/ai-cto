#!/usr/bin/env python3
import json
import os
import sys


class I18n:
    def __init__(self, locale='en'):
        self.locale = locale
        self.translations = self.load_translations()

    def load_translations(self):
        locale_file = os.path.join('locales', f'{self.locale}.json')
        if not os.path.exists(locale_file):
            locale_file = os.path.join('locales', 'en.json')
        
        with open(locale_file, 'r', encoding='utf-8') as f:
            return json.load(f)

    def translate(self, key):
        return self.translations.get(key, key)


def main():
    locale = os.environ.get('LANG', 'en')
    
    if locale.startswith('zh'):
        locale = 'zh'
    else:
        locale = 'en'
    
    i18n = I18n(locale)
    
    print(f"{i18n.translate('greeting')}!")
    print(f"{i18n.translate('welcome')}!")
    print()
    print(f"{i18n.translate('who_are_you')}")
    print(f"{i18n.translate('introduction')}.")
    print()
    print(f"{i18n.translate('nice_to_meet_you')}!")
    print(f"{i18n.translate('goodbye')}!")


if __name__ == '__main__':
    main()

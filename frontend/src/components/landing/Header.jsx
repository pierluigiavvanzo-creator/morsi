import React from 'react';
import { useLanguage } from '../../context/LanguageContext';
import { Button } from '../ui/button';
import { Rocket, Globe } from 'lucide-react';

export const Header = ({ onBuyClick }) => {
  const { language, toggleLanguage, t } = useLanguage();

  return (
    <header className="fixed top-0 left-0 right-0 z-50 bg-white/80 backdrop-blur-md border-b border-amber-100">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          {/* Logo */}
          <div className="flex items-center gap-2">
            <div className="w-10 h-10 bg-gradient-to-br from-amber-400 to-orange-500 rounded-xl flex items-center justify-center shadow-lg shadow-orange-200">
              <Rocket className="w-5 h-5 text-white" />
            </div>
            <span className="font-bold text-lg text-slate-800 hidden sm:block">
              {t('header.logo')}
            </span>
          </div>

          {/* Right side actions */}
          <div className="flex items-center gap-3">
            {/* Language Toggle */}
            <button
              onClick={toggleLanguage}
              className="flex items-center gap-2 px-3 py-2 rounded-lg bg-slate-100 hover:bg-slate-200 transition-colors text-sm font-medium text-slate-700"
            >
              <Globe className="w-4 h-4" />
              <span className="uppercase">{language === 'it' ? 'EN' : 'IT'}</span>
            </button>

            {/* CTA Button */}
            <Button
              onClick={onBuyClick}
              className="bg-gradient-to-r from-orange-500 to-amber-500 hover:from-orange-600 hover:to-amber-600 text-white font-semibold shadow-lg shadow-orange-200 hover:shadow-orange-300 transition-all hover:scale-105"
            >
              {t('header.cta')}
            </Button>
          </div>
        </div>
      </div>
    </header>
  );
};

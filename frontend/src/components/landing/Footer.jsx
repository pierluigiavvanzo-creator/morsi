import React from 'react';
import { useLanguage } from '../../context/LanguageContext';
import { Rocket, Heart } from 'lucide-react';

export const Footer = () => {
  const { t } = useLanguage();

  return (
    <footer className="bg-slate-900 text-white py-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex flex-col items-center text-center">
          {/* Logo */}
          <div className="flex items-center gap-3 mb-6">
            <div className="w-12 h-12 bg-gradient-to-br from-amber-400 to-orange-500 rounded-xl flex items-center justify-center">
              <Rocket className="w-6 h-6 text-white" />
            </div>
            <span className="font-bold text-xl">
              {t('header.logo')}
            </span>
          </div>

          {/* Tagline */}
          <p className="text-slate-400 mb-8 max-w-md">
            {t('footer.tagline')}
          </p>

          {/* Links */}
          <div className="flex flex-wrap justify-center gap-6 mb-8">
            <a href="#" className="text-slate-400 hover:text-white transition-colors">
              {t('footer.links.privacy')}
            </a>
            <a href="#" className="text-slate-400 hover:text-white transition-colors">
              {t('footer.links.terms')}
            </a>
            <a href="#" className="text-slate-400 hover:text-white transition-colors">
              {t('footer.links.contact')}
            </a>
          </div>

          {/* Divider */}
          <div className="w-full max-w-xs h-px bg-slate-700 mb-8" />

          {/* Copyright */}
          <p className="text-slate-500 text-sm flex items-center gap-2">
            {t('footer.copyright')}
            <Heart className="w-4 h-4 text-red-500 animate-pulse" />
          </p>
        </div>
      </div>
    </footer>
  );
};

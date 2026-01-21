import React from 'react';
import { useLanguage } from '../../context/LanguageContext';
import { Button } from '../ui/button';
import { Badge } from '../ui/badge';
import { images } from '../../data/mock';
import { Sparkles, Shield, ArrowDown } from 'lucide-react';

export const HeroSection = ({ onBuyClick, onLearnMore }) => {
  const { t } = useLanguage();

  return (
    <section className="relative min-h-screen pt-20 overflow-hidden bg-gradient-to-b from-cyan-50 via-amber-50 to-white">
      {/* Decorative elements */}
      <div className="absolute top-20 left-10 w-20 h-20 bg-yellow-300/30 rounded-full blur-2xl animate-pulse" />
      <div className="absolute top-40 right-20 w-32 h-32 bg-cyan-300/30 rounded-full blur-3xl animate-pulse" style={{ animationDelay: '1s' }} />
      <div className="absolute bottom-40 left-1/4 w-24 h-24 bg-orange-300/30 rounded-full blur-2xl animate-pulse" style={{ animationDelay: '2s' }} />
      
      {/* Stars decoration */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        {[...Array(20)].map((_, i) => (
          <div
            key={i}
            className="absolute w-1 h-1 bg-amber-400 rounded-full animate-twinkle"
            style={{
              top: `${Math.random() * 60}%`,
              left: `${Math.random() * 100}%`,
              animationDelay: `${Math.random() * 3}s`
            }}
          />
        ))}
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-12 pb-20">
        <div className="grid lg:grid-cols-2 gap-12 items-center">
          {/* Left content */}
          <div className="text-left space-y-8">
            {/* Badge */}
            <Badge className="inline-flex items-center gap-2 bg-amber-100 text-amber-700 border-amber-200 px-4 py-2 text-sm font-medium">
              <Sparkles className="w-4 h-4" />
              {t('hero.badge')}
            </Badge>

            {/* Headline */}
            <h1 className="text-4xl sm:text-5xl lg:text-6xl font-extrabold text-slate-800 leading-tight">
              {t('hero.headline')}
            </h1>

            {/* Subheadline */}
            <p className="text-lg sm:text-xl text-slate-600 leading-relaxed max-w-xl">
              {t('hero.subheadline')}
            </p>

            {/* CTAs */}
            <div className="flex flex-col sm:flex-row gap-4">
              <Button
                onClick={onBuyClick}
                size="lg"
                className="bg-gradient-to-r from-orange-500 to-amber-500 hover:from-orange-600 hover:to-amber-600 text-white font-bold text-lg px-8 py-6 shadow-xl shadow-orange-200 hover:shadow-orange-300 transition-all hover:scale-105 rounded-xl"
              >
                {t('hero.cta')}
              </Button>
              <Button
                onClick={onLearnMore}
                variant="outline"
                size="lg"
                className="border-2 border-slate-300 text-slate-700 font-semibold text-lg px-8 py-6 hover:bg-slate-100 rounded-xl"
              >
                <ArrowDown className="w-5 h-5 mr-2" />
                {t('hero.secondaryCta')}
              </Button>
            </div>

            {/* Trust badge */}
            <div className="flex items-center gap-2 text-slate-600">
              <Shield className="w-5 h-5 text-emerald-500" />
              <span className="text-sm font-medium">{t('hero.trustBadge')}</span>
            </div>
          </div>

          {/* Right - Hero Image */}
          <div className="relative">
            <div className="relative z-10">
              <img
                src={images.hero}
                alt="Space rocket illustration"
                className="w-full max-w-lg mx-auto drop-shadow-2xl animate-float"
              />
            </div>
            {/* Background decoration */}
            <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-80 h-80 bg-gradient-to-br from-cyan-200/50 to-amber-200/50 rounded-full blur-3xl" />
          </div>
        </div>
      </div>

      {/* Wave separator */}
      <div className="absolute bottom-0 left-0 right-0">
        <svg viewBox="0 0 1440 120" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M0 120L60 110C120 100 240 80 360 70C480 60 600 60 720 65C840 70 960 80 1080 85C1200 90 1320 90 1380 90L1440 90V120H1380C1320 120 1200 120 1080 120C960 120 840 120 720 120C600 120 480 120 360 120C240 120 120 120 60 120H0Z" fill="white"/>
        </svg>
      </div>
    </section>
  );
};

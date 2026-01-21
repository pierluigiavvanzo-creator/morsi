import React, { useState } from 'react';
import { useLanguage } from '../../context/LanguageContext';
import { Button } from '../ui/button';
import { Card, CardContent } from '../ui/card';
import { Badge } from '../ui/badge';
import { Check, Shield, Lock, Loader2 } from 'lucide-react';

export const PricingSection = ({ onBuyClick, isLoading }) => {
  const { t } = useLanguage();
  const features = t('pricing.features');

  return (
    <section id="pricing" className="py-24 bg-gradient-to-b from-slate-50 to-white">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section header */}
        <div className="text-center mb-12">
          <h2 className="text-3xl sm:text-4xl font-bold text-slate-800 mb-4">
            {t('pricing.title')}
          </h2>
          <p className="text-lg text-slate-600">
            {t('pricing.subtitle')}
          </p>
        </div>

        {/* Pricing card */}
        <Card className="relative overflow-hidden border-2 border-amber-200 shadow-2xl">
          {/* Discount badge */}
          <div className="absolute top-4 right-4">
            <Badge className="bg-red-500 text-white font-bold text-lg px-4 py-2">
              {t('pricing.discount')}
            </Badge>
          </div>

          {/* Decorative top */}
          <div className="h-2 bg-gradient-to-r from-orange-400 via-amber-400 to-yellow-400" />

          <CardContent className="p-8 sm:p-12">
            <div className="grid lg:grid-cols-2 gap-8 items-center">
              {/* Price */}
              <div className="text-center lg:text-left">
                <div className="mb-4">
                  <span className="text-slate-400 line-through text-2xl">
                    {t('pricing.originalPrice')}
                  </span>
                </div>
                <div className="flex items-baseline justify-center lg:justify-start gap-2 mb-6">
                  <span className="text-6xl font-extrabold text-slate-800">
                    {t('pricing.salePrice')}
                  </span>
                </div>

                {/* CTA Button */}
                <Button
                  onClick={onBuyClick}
                  disabled={isLoading}
                  size="lg"
                  className="w-full sm:w-auto bg-gradient-to-r from-orange-500 to-amber-500 hover:from-orange-600 hover:to-amber-600 text-white font-bold text-lg px-10 py-7 shadow-xl shadow-orange-200 hover:shadow-orange-300 transition-all hover:scale-105 rounded-xl disabled:opacity-70 disabled:cursor-not-allowed"
                >
                  {isLoading ? (
                    <>
                      <Loader2 className="w-5 h-5 mr-2 animate-spin" />
                      Caricamento...
                    </>
                  ) : (
                    t('pricing.cta')
                  )}
                </Button>

                {/* Trust badges */}
                <div className="flex flex-col sm:flex-row items-center justify-center lg:justify-start gap-4 mt-6 text-sm text-slate-600">
                  <div className="flex items-center gap-2">
                    <Shield className="w-4 h-4 text-emerald-500" />
                    <span>{t('pricing.guarantee')}</span>
                  </div>
                  <div className="flex items-center gap-2">
                    <Lock className="w-4 h-4 text-slate-500" />
                    <span>{t('pricing.securePayment')}</span>
                  </div>
                </div>
              </div>

              {/* Features list */}
              <div className="bg-slate-50 rounded-2xl p-6">
                <h4 className="font-bold text-slate-800 mb-4 text-lg">
                  {t('whatsInside.title')}
                </h4>
                <ul className="space-y-3">
                  {features.map((feature, index) => (
                    <li key={index} className="flex items-center gap-3">
                      <div className="w-6 h-6 bg-emerald-100 rounded-full flex items-center justify-center flex-shrink-0">
                        <Check className="w-4 h-4 text-emerald-600" />
                      </div>
                      <span className="text-slate-700">{feature}</span>
                    </li>
                  ))}
                </ul>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>
    </section>
  );
};

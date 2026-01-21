import React from 'react';
import { useLanguage } from '../../context/LanguageContext';
import { Card, CardContent } from '../ui/card';
import { Rocket, Printer, Trophy } from 'lucide-react';

const iconMap = {
  Rocket: Rocket,
  Printer: Printer,
  Trophy: Trophy
};

export const BenefitsSection = () => {
  const { t } = useLanguage();
  const benefits = t('benefits.items');

  return (
    <section className="py-24 bg-white">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section header */}
        <div className="text-center mb-16">
          <h2 className="text-3xl sm:text-4xl font-bold text-slate-800 mb-4">
            {t('benefits.title')}
          </h2>
          <p className="text-lg text-slate-600 max-w-2xl mx-auto">
            {t('benefits.subtitle')}
          </p>
        </div>

        {/* Benefits grid */}
        <div className="grid md:grid-cols-3 gap-8">
          {benefits.map((benefit, index) => {
            const Icon = iconMap[benefit.icon];
            const colors = [
              { bg: 'from-orange-400 to-amber-400', shadow: 'shadow-orange-200', light: 'bg-orange-50' },
              { bg: 'from-cyan-400 to-teal-400', shadow: 'shadow-cyan-200', light: 'bg-cyan-50' },
              { bg: 'from-yellow-400 to-amber-400', shadow: 'shadow-yellow-200', light: 'bg-yellow-50' }
            ][index];

            return (
              <Card
                key={index}
                className="group border-0 shadow-lg hover:shadow-xl transition-all duration-300 hover:-translate-y-2 overflow-hidden"
              >
                <CardContent className="p-8">
                  <div className={`w-16 h-16 ${colors.light} rounded-2xl flex items-center justify-center mb-6 group-hover:scale-110 transition-transform`}>
                    <div className={`w-12 h-12 bg-gradient-to-br ${colors.bg} rounded-xl flex items-center justify-center shadow-lg ${colors.shadow}`}>
                      <Icon className="w-6 h-6 text-white" />
                    </div>
                  </div>
                  <h3 className="text-xl font-bold text-slate-800 mb-3">
                    {benefit.title}
                  </h3>
                  <p className="text-slate-600 leading-relaxed">
                    {benefit.description}
                  </p>
                </CardContent>
              </Card>
            );
          })}
        </div>
      </div>
    </section>
  );
};

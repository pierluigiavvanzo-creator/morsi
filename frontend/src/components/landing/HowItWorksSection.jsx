import React from 'react';
import { useLanguage } from '../../context/LanguageContext';
import { CreditCard, Download, Printer } from 'lucide-react';

const stepIcons = [CreditCard, Download, Printer];

export const HowItWorksSection = () => {
  const { t } = useLanguage();
  const steps = t('howItWorks.steps');

  const stepColors = [
    { bg: 'bg-orange-500', light: 'bg-orange-100', text: 'text-orange-600' },
    { bg: 'bg-cyan-500', light: 'bg-cyan-100', text: 'text-cyan-600' },
    { bg: 'bg-amber-500', light: 'bg-amber-100', text: 'text-amber-600' }
  ];

  return (
    <section className="py-24 bg-slate-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section header */}
        <div className="text-center mb-16">
          <h2 className="text-3xl sm:text-4xl font-bold text-slate-800 mb-4">
            {t('howItWorks.title')}
          </h2>
          <p className="text-lg text-slate-600 max-w-2xl mx-auto">
            {t('howItWorks.subtitle')}
          </p>
        </div>

        {/* Steps */}
        <div className="relative">
          {/* Connector line */}
          <div className="hidden lg:block absolute top-24 left-1/6 right-1/6 h-1 bg-gradient-to-r from-orange-200 via-cyan-200 to-amber-200 rounded-full" />

          <div className="grid md:grid-cols-3 gap-8 lg:gap-12">
            {steps.map((step, index) => {
              const Icon = stepIcons[index];
              const colors = stepColors[index];

              return (
                <div key={index} className="relative text-center group">
                  {/* Step number */}
                  <div className="relative inline-block mb-6">
                    <div className={`w-20 h-20 ${colors.light} rounded-2xl flex items-center justify-center mx-auto group-hover:scale-110 transition-transform duration-300`}>
                      <div className={`w-14 h-14 ${colors.bg} rounded-xl flex items-center justify-center shadow-lg`}>
                        <Icon className="w-7 h-7 text-white" />
                      </div>
                    </div>
                    {/* Step badge */}
                    <div className={`absolute -top-2 -right-2 w-8 h-8 ${colors.bg} rounded-full flex items-center justify-center text-white font-bold text-sm shadow-lg`}>
                      {step.step}
                    </div>
                  </div>

                  {/* Content */}
                  <h3 className="text-xl font-bold text-slate-800 mb-3">
                    {step.title}
                  </h3>
                  <p className="text-slate-600 leading-relaxed max-w-xs mx-auto">
                    {step.description}
                  </p>
                </div>
              );
            })}
          </div>
        </div>
      </div>
    </section>
  );
};

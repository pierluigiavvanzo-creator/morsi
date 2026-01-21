import React from 'react';
import { useLanguage } from '../../context/LanguageContext';
import { Card, CardContent } from '../ui/card';
import { Badge } from '../ui/badge';
import { images } from '../../data/mock';
import { Star, FileText, Award } from 'lucide-react';

export const WhatsInsideSection = () => {
  const { t } = useLanguage();
  const missions = t('whatsInside.missions');

  const missionColors = [
    { border: 'border-orange-200', bg: 'bg-orange-50', accent: 'text-orange-600', badge: 'bg-orange-100 text-orange-700' },
    { border: 'border-cyan-200', bg: 'bg-cyan-50', accent: 'text-cyan-600', badge: 'bg-cyan-100 text-cyan-700' },
    { border: 'border-yellow-200', bg: 'bg-yellow-50', accent: 'text-yellow-600', badge: 'bg-yellow-100 text-yellow-700' }
  ];

  return (
    <section className="py-24 bg-gradient-to-b from-white to-slate-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section header */}
        <div className="text-center mb-16">
          <h2 className="text-3xl sm:text-4xl font-bold text-slate-800 mb-4">
            {t('whatsInside.title')}
          </h2>
          <p className="text-lg text-slate-600 max-w-2xl mx-auto">
            {t('whatsInside.subtitle')}
          </p>
        </div>

        {/* Missions grid */}
        <div className="grid lg:grid-cols-3 gap-8 mb-12">
          {missions.map((mission, index) => {
            const colors = missionColors[index];
            return (
              <Card
                key={index}
                className={`${colors.border} border-2 shadow-lg hover:shadow-xl transition-all duration-300 overflow-hidden group`}
              >
                <div className={`${colors.bg} p-6 border-b ${colors.border}`}>
                  <div className="flex items-center justify-between">
                    <h3 className={`font-bold text-lg ${colors.accent}`}>
                      {mission.name}
                    </h3>
                    <Badge className={colors.badge}>
                      <Award className="w-3 h-3 mr-1" />
                      {mission.badge}
                    </Badge>
                  </div>
                </div>
                <CardContent className="p-6">
                  <ul className="space-y-3">
                    {mission.worksheets.map((worksheet, wIndex) => (
                      <li key={wIndex} className="flex items-start gap-3 group-hover:translate-x-1 transition-transform" style={{ transitionDelay: `${wIndex * 50}ms` }}>
                        <FileText className={`w-5 h-5 ${colors.accent} flex-shrink-0 mt-0.5`} />
                        <span className="text-slate-700">{worksheet}</span>
                      </li>
                    ))}
                  </ul>
                </CardContent>
              </Card>
            );
          })}
        </div>

        {/* Total items banner */}
        <div className="relative overflow-hidden rounded-2xl bg-gradient-to-r from-slate-800 to-slate-900 p-8 text-center">
          <div className="absolute inset-0 overflow-hidden">
            <img
              src={images.planets}
              alt="Planets"
              className="absolute -right-20 -top-10 w-64 opacity-20"
            />
          </div>
          <div className="relative z-10">
            <div className="flex flex-col sm:flex-row items-center justify-center gap-4 sm:gap-8">
              <div className="flex items-center gap-3">
                <div className="w-12 h-12 bg-amber-400 rounded-xl flex items-center justify-center">
                  <FileText className="w-6 h-6 text-slate-900" />
                </div>
                <span className="text-2xl font-bold text-white">
                  {t('whatsInside.totalItems')}
                </span>
              </div>
              <div className="hidden sm:block w-px h-12 bg-slate-600" />
              <div className="flex items-center gap-3">
                <div className="w-12 h-12 bg-cyan-400 rounded-xl flex items-center justify-center">
                  <Star className="w-6 h-6 text-slate-900" />
                </div>
                <span className="text-2xl font-bold text-white">
                  {t('whatsInside.bonus')}
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

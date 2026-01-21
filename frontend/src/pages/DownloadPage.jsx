import React, { useState, useEffect } from 'react';
import { useLanguage } from '../context/LanguageContext';
import { Button } from '../components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Badge } from '../components/ui/badge';
import { 
  Download, 
  FileText, 
  Rocket, 
  Star, 
  CheckCircle, 
  Globe,
  ArrowLeft 
} from 'lucide-react';
import { Link } from 'react-router-dom';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;

const translations = {
  it: {
    title: "I Tuoi PDF sono Pronti!",
    subtitle: "Scarica tutti i materiali del kit \"Missioni nello Spazio\"",
    mission: "Missione",
    download: "Scarica",
    downloadAll: "Scarica Tutti i PDF",
    backHome: "Torna alla Home",
    instructions: "Istruzioni",
    instructionsList: [
      "Clicca su ogni PDF per scaricarlo",
      "Stampa i materiali su carta bianca",
      "Completa le attività con il tuo bambino",
      "Guadagna badge completando le missioni!"
    ],
    missions: {
      1: "Sistema Solare",
      2: "Vita da Astronauta", 
      3: "Allunaggio"
    },
    badge: "Badge",
    totalFiles: "file totali"
  },
  en: {
    title: "Your PDFs are Ready!",
    subtitle: "Download all materials from the \"Space Missions\" kit",
    mission: "Mission",
    download: "Download",
    downloadAll: "Download All PDFs",
    backHome: "Back to Home",
    instructions: "Instructions",
    instructionsList: [
      "Click on each PDF to download it",
      "Print the materials on white paper",
      "Complete the activities with your child",
      "Earn badges by completing missions!"
    ],
    missions: {
      1: "Solar System",
      2: "Astronaut Life",
      3: "Moon Landing"
    },
    badge: "Badge",
    totalFiles: "total files"
  }
};

const missionColors = {
  1: { bg: 'bg-orange-50', border: 'border-orange-200', accent: 'text-orange-600', badge: 'bg-orange-100 text-orange-700' },
  2: { bg: 'bg-cyan-50', border: 'border-cyan-200', accent: 'text-cyan-600', badge: 'bg-cyan-100 text-cyan-700' },
  3: { bg: 'bg-amber-50', border: 'border-amber-200', accent: 'text-amber-600', badge: 'bg-amber-100 text-amber-700' }
};

const DownloadPage = () => {
  const { language, toggleLanguage } = useLanguage();
  const t = translations[language];
  const [pdfs, setPdfs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [downloadedIds, setDownloadedIds] = useState(new Set());

  useEffect(() => {
    fetchPdfs();
  }, []);

  const fetchPdfs = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/pdfs`);
      const data = await response.json();
      setPdfs(data);
    } catch (error) {
      console.error('Error fetching PDFs:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleDownload = (pdf) => {
    // Open download in new tab
    window.open(`${BACKEND_URL}${pdf.download_url}`, '_blank');
    setDownloadedIds(prev => new Set([...prev, pdf.id]));
  };

  const groupedByMission = pdfs.reduce((acc, pdf) => {
    if (!acc[pdf.mission]) {
      acc[pdf.mission] = [];
    }
    acc[pdf.mission].push(pdf);
    return acc;
  }, {});

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-b from-cyan-50 to-white">
        <div className="text-center">
          <Rocket className="w-12 h-12 text-orange-500 animate-bounce mx-auto mb-4" />
          <p className="text-slate-600">Loading...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-b from-cyan-50 via-amber-50 to-white">
      {/* Header */}
      <header className="bg-white/80 backdrop-blur-md border-b border-amber-100 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center gap-2">
              <div className="w-10 h-10 bg-gradient-to-br from-amber-400 to-orange-500 rounded-xl flex items-center justify-center shadow-lg shadow-orange-200">
                <Rocket className="w-5 h-5 text-white" />
              </div>
              <span className="font-bold text-lg text-slate-800">
                {language === 'it' ? 'Missioni nello Spazio' : 'Space Missions'}
              </span>
            </div>
            <button
              onClick={toggleLanguage}
              className="flex items-center gap-2 px-3 py-2 rounded-lg bg-slate-100 hover:bg-slate-200 transition-colors text-sm font-medium text-slate-700"
            >
              <Globe className="w-4 h-4" />
              <span className="uppercase">{language === 'it' ? 'EN' : 'IT'}</span>
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        {/* Success Header */}
        <div className="text-center mb-12">
          <div className="w-20 h-20 bg-emerald-100 rounded-full flex items-center justify-center mx-auto mb-6">
            <CheckCircle className="w-10 h-10 text-emerald-500" />
          </div>
          <h1 className="text-3xl sm:text-4xl font-bold text-slate-800 mb-3">
            {t.title}
          </h1>
          <p className="text-lg text-slate-600">
            {t.subtitle}
          </p>
          <Badge className="mt-4 bg-amber-100 text-amber-700 text-sm">
            {pdfs.length} {t.totalFiles}
          </Badge>
        </div>

        {/* Instructions Card */}
        <Card className="mb-8 border-2 border-cyan-200 bg-cyan-50">
          <CardHeader>
            <CardTitle className="text-cyan-700 flex items-center gap-2">
              <Star className="w-5 h-5" />
              {t.instructions}
            </CardTitle>
          </CardHeader>
          <CardContent>
            <ol className="space-y-2">
              {t.instructionsList.map((instruction, index) => (
                <li key={index} className="flex items-start gap-3 text-slate-700">
                  <span className="w-6 h-6 bg-cyan-200 rounded-full flex items-center justify-center text-cyan-700 font-bold text-sm flex-shrink-0">
                    {index + 1}
                  </span>
                  {instruction}
                </li>
              ))}
            </ol>
          </CardContent>
        </Card>

        {/* Mission Cards */}
        {[1, 2, 3].map(missionNum => {
          const missionPdfs = groupedByMission[missionNum] || [];
          const colors = missionColors[missionNum];
          
          return (
            <Card key={missionNum} className={`mb-6 ${colors.border} border-2`}>
              <CardHeader className={colors.bg}>
                <div className="flex items-center justify-between">
                  <CardTitle className={`${colors.accent} flex items-center gap-2`}>
                    <Rocket className="w-5 h-5" />
                    {t.mission} {missionNum}: {t.missions[missionNum]}
                  </CardTitle>
                  <Badge className={colors.badge}>
                    {t.badge} {missionNum === 1 ? (language === 'it' ? 'Esploratore' : 'Explorer') : 
                              missionNum === 2 ? (language === 'it' ? 'Astronauta' : 'Astronaut') : 
                              (language === 'it' ? 'Comandante' : 'Commander')}
                  </Badge>
                </div>
              </CardHeader>
              <CardContent className="pt-6">
                <div className="space-y-3">
                  {missionPdfs.map(pdf => (
                    <div 
                      key={pdf.id}
                      className="flex items-center justify-between p-4 bg-white rounded-lg border border-slate-200 hover:border-slate-300 hover:shadow-sm transition-all"
                    >
                      <div className="flex items-center gap-3">
                        <div className={`w-10 h-10 ${colors.bg} rounded-lg flex items-center justify-center`}>
                          <FileText className={`w-5 h-5 ${colors.accent}`} />
                        </div>
                        <div>
                          <p className="font-medium text-slate-800">
                            {language === 'it' ? pdf.title_it : pdf.title_en}
                          </p>
                          <p className="text-sm text-slate-500">{pdf.filename}</p>
                        </div>
                      </div>
                      <Button
                        onClick={() => handleDownload(pdf)}
                        size="sm"
                        className={downloadedIds.has(pdf.id) 
                          ? "bg-emerald-500 hover:bg-emerald-600" 
                          : "bg-slate-800 hover:bg-slate-900"
                        }
                      >
                        {downloadedIds.has(pdf.id) ? (
                          <CheckCircle className="w-4 h-4 mr-1" />
                        ) : (
                          <Download className="w-4 h-4 mr-1" />
                        )}
                        {t.download}
                      </Button>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          );
        })}

        {/* Back to Home */}
        <div className="text-center mt-12">
          <Link to="/">
            <Button variant="outline" className="gap-2">
              <ArrowLeft className="w-4 h-4" />
              {t.backHome}
            </Button>
          </Link>
        </div>
      </main>
    </div>
  );
};

export default DownloadPage;

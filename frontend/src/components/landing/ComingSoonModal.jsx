import React, { useState } from 'react';
import { useLanguage } from '../../context/LanguageContext';
import { Button } from '../ui/button';
import { Input } from '../ui/input';
import { Label } from '../ui/label';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
} from '../ui/dialog';
import { Rocket, Mail, CheckCircle, Loader2, Bell } from 'lucide-react';

const translations = {
  it: {
    title: 'Stiamo preparando il lancio!',
    description: 'Il kit "Missioni nello Spazio" sarà disponibile molto presto. Lascia la tua email per essere tra i primi a saperlo e ricevere uno sconto esclusivo!',
    emailLabel: 'La tua email',
    emailPlaceholder: 'nome@esempio.com',
    submitButton: 'Avvisami al lancio',
    submitting: 'Invio in corso...',
    successTitle: 'Perfetto!',
    successMessage: 'Ti avviseremo non appena il kit sarà disponibile. Controlla la tua casella email!',
    closeButton: 'Chiudi',
    badge: 'Coming Soon',
    discount: 'Sconto esclusivo per i primi iscritti!'
  },
  en: {
    title: "We're preparing for launch!",
    description: 'The "Space Missions" kit will be available very soon. Leave your email to be among the first to know and receive an exclusive discount!',
    emailLabel: 'Your email',
    emailPlaceholder: 'name@example.com',
    submitButton: 'Notify me at launch',
    submitting: 'Sending...',
    successTitle: 'Perfect!',
    successMessage: "We'll notify you as soon as the kit is available. Check your inbox!",
    closeButton: 'Close',
    badge: 'Coming Soon',
    discount: 'Exclusive discount for early subscribers!'
  }
};

export const ComingSoonModal = ({ isOpen, onClose }) => {
  const { language } = useLanguage();
  const t = translations[language];
  
  const [email, setEmail] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isSuccess, setIsSuccess] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    
    if (!email || !email.includes('@')) {
      setError(language === 'it' ? 'Inserisci un\'email valida' : 'Please enter a valid email');
      return;
    }

    setIsSubmitting(true);
    
    try {
      const response = await fetch(`${process.env.REACT_APP_BACKEND_URL}/api/email/subscribe`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          email,
          language,
          source: 'coming_soon_modal'
        }),
      });

      if (response.ok) {
        setIsSuccess(true);
        setEmail('');
      } else {
        const data = await response.json();
        setError(data.detail || (language === 'it' ? 'Errore durante l\'iscrizione' : 'Error during subscription'));
      }
    } catch (err) {
      setError(language === 'it' ? 'Errore di connessione' : 'Connection error');
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleClose = () => {
    setIsSuccess(false);
    setEmail('');
    setError('');
    onClose();
  };

  return (
    <Dialog open={isOpen} onOpenChange={handleClose}>
      <DialogContent className="sm:max-w-md">
        {!isSuccess ? (
          <>
            <DialogHeader className="text-center">
              {/* Rocket animation */}
              <div className="mx-auto mb-4 relative">
                <div className="w-20 h-20 bg-gradient-to-br from-amber-100 to-orange-100 rounded-full flex items-center justify-center">
                  <div className="w-14 h-14 bg-gradient-to-br from-orange-400 to-amber-500 rounded-full flex items-center justify-center animate-bounce-subtle">
                    <Rocket className="w-7 h-7 text-white" />
                  </div>
                </div>
                {/* Badge */}
                <span className="absolute -top-1 -right-1 bg-cyan-500 text-white text-xs font-bold px-2 py-1 rounded-full">
                  {t.badge}
                </span>
              </div>
              
              <DialogTitle className="text-2xl font-bold text-slate-800">
                {t.title}
              </DialogTitle>
              <DialogDescription className="text-slate-600 mt-2">
                {t.description}
              </DialogDescription>
            </DialogHeader>

            {/* Discount badge */}
            <div className="flex items-center justify-center gap-2 py-3 px-4 bg-amber-50 rounded-lg border border-amber-200">
              <Bell className="w-4 h-4 text-amber-600" />
              <span className="text-sm font-medium text-amber-700">{t.discount}</span>
            </div>

            {/* Email form */}
            <form onSubmit={handleSubmit} className="space-y-4 mt-4">
              <div className="space-y-2">
                <Label htmlFor="email" className="text-slate-700">{t.emailLabel}</Label>
                <div className="relative">
                  <Mail className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-slate-400" />
                  <Input
                    id="email"
                    type="email"
                    placeholder={t.emailPlaceholder}
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    className="pl-10 h-12"
                    disabled={isSubmitting}
                  />
                </div>
                {error && (
                  <p className="text-sm text-red-500">{error}</p>
                )}
              </div>
              
              <Button
                type="submit"
                disabled={isSubmitting}
                className="w-full h-12 bg-gradient-to-r from-orange-500 to-amber-500 hover:from-orange-600 hover:to-amber-600 text-white font-semibold"
              >
                {isSubmitting ? (
                  <>
                    <Loader2 className="w-5 h-5 mr-2 animate-spin" />
                    {t.submitting}
                  </>
                ) : (
                  t.submitButton
                )}
              </Button>
            </form>
          </>
        ) : (
          /* Success state */
          <div className="text-center py-6">
            <div className="w-20 h-20 bg-emerald-100 rounded-full flex items-center justify-center mx-auto mb-4">
              <CheckCircle className="w-10 h-10 text-emerald-500" />
            </div>
            <DialogTitle className="text-2xl font-bold text-slate-800 mb-2">
              {t.successTitle}
            </DialogTitle>
            <DialogDescription className="text-slate-600">
              {t.successMessage}
            </DialogDescription>
            <Button
              onClick={handleClose}
              className="mt-6 bg-slate-800 hover:bg-slate-900 text-white"
            >
              {t.closeButton}
            </Button>
          </div>
        )}
      </DialogContent>
    </Dialog>
  );
};

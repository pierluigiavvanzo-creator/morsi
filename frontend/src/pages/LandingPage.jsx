import React, { useState, useCallback } from 'react';
import { Header } from '../components/landing/Header';
import { HeroSection } from '../components/landing/HeroSection';
import { BenefitsSection } from '../components/landing/BenefitsSection';
import { WhatsInsideSection } from '../components/landing/WhatsInsideSection';
import { HowItWorksSection } from '../components/landing/HowItWorksSection';
import { PricingSection } from '../components/landing/PricingSection';
import { FAQSection } from '../components/landing/FAQSection';
import { Footer } from '../components/landing/Footer';
import { toast } from 'sonner';
import { useLanguage } from '../context/LanguageContext';

const LandingPage = () => {
  const [isLoading, setIsLoading] = useState(false);
  const { language } = useLanguage();

  const scrollToPricing = useCallback(() => {
    const pricingSection = document.getElementById('pricing');
    if (pricingSection) {
      pricingSection.scrollIntoView({ behavior: 'smooth' });
    }
  }, []);

  const scrollToWhatsInside = useCallback(() => {
    const whatsInsideSection = document.querySelector('section:nth-of-type(3)');
    if (whatsInsideSection) {
      whatsInsideSection.scrollIntoView({ behavior: 'smooth' });
    }
  }, []);

  const handleBuyClick = useCallback(async () => {
    setIsLoading(true);
    try {
      // Mock checkout - will be replaced with real Stripe integration
      toast.info(
        language === 'it' 
          ? 'Reindirizzamento al pagamento...' 
          : 'Redirecting to payment...'
      );
      
      // Simulating API call delay
      await new Promise(resolve => setTimeout(resolve, 1500));
      
      // This will be replaced with actual Stripe checkout
      toast.success(
        language === 'it'
          ? 'Integrazione Stripe pronta per il backend!'
          : 'Stripe integration ready for backend!'
      );
    } catch (error) {
      toast.error(
        language === 'it'
          ? 'Errore durante il checkout'
          : 'Error during checkout'
      );
    } finally {
      setIsLoading(false);
    }
  }, [language]);

  return (
    <div className="min-h-screen">
      <Header onBuyClick={scrollToPricing} />
      <main>
        <HeroSection 
          onBuyClick={scrollToPricing} 
          onLearnMore={scrollToWhatsInside} 
        />
        <BenefitsSection />
        <WhatsInsideSection />
        <HowItWorksSection />
        <PricingSection 
          onBuyClick={handleBuyClick} 
          isLoading={isLoading} 
        />
        <FAQSection />
      </main>
      <Footer />
    </div>
  );
};

export default LandingPage;

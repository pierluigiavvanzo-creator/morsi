import React, { useState, useCallback } from 'react';
import { Header } from '../components/landing/Header';
import { HeroSection } from '../components/landing/HeroSection';
import { BenefitsSection } from '../components/landing/BenefitsSection';
import { WhatsInsideSection } from '../components/landing/WhatsInsideSection';
import { HowItWorksSection } from '../components/landing/HowItWorksSection';
import { PricingSection } from '../components/landing/PricingSection';
import { FAQSection } from '../components/landing/FAQSection';
import { Footer } from '../components/landing/Footer';
import { ComingSoonModal } from '../components/landing/ComingSoonModal';
import { Toaster } from '../components/ui/sonner';

const LandingPage = () => {
  const [isModalOpen, setIsModalOpen] = useState(false);

  const scrollToPricing = useCallback(() => {
    const pricingSection = document.getElementById('pricing');
    if (pricingSection) {
      pricingSection.scrollIntoView({ behavior: 'smooth' });
    }
  }, []);

  const scrollToWhatsInside = useCallback(() => {
    const benefitsSection = document.querySelector('section:nth-of-type(2)');
    if (benefitsSection) {
      benefitsSection.scrollIntoView({ behavior: 'smooth' });
    }
  }, []);

  const handleBuyClick = useCallback(() => {
    setIsModalOpen(true);
  }, []);

  return (
    <div className="min-h-screen">
      <Header onBuyClick={scrollToPricing} />
      <main>
        <HeroSection 
          onBuyClick={handleBuyClick} 
          onLearnMore={scrollToWhatsInside} 
        />
        <BenefitsSection />
        <WhatsInsideSection />
        <HowItWorksSection />
        <PricingSection 
          onBuyClick={handleBuyClick} 
          isLoading={false} 
        />
        <FAQSection />
      </main>
      <Footer />
      
      {/* Coming Soon Modal */}
      <ComingSoonModal 
        isOpen={isModalOpen} 
        onClose={() => setIsModalOpen(false)} 
      />
    </div>
  );
};

export default LandingPage;

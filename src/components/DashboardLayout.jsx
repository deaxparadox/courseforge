import React, { useState, useEffect } from 'react';
import { Navbar } from './Navbar';
import { Sidebar } from './Sidebar';
import { ContentArea } from './ContentArea';
import { useLocation } from 'react-router-dom';
import { ContentModal } from './ContentModal';
import { LiveProductIdeasModal } from './module_2/LiveProductIdeasModal';
import { EvergreenModal } from './module_2/EvergreenModal';
import { ProductLadderModal } from './module_2/ProductLadderModal';
import { CourseStructureModal } from './module_2/CourseStructureModal';
import { SubscriptionProductModal } from './module_2/SubscriptionProductModal';
import { PackagingProcessModal } from './module_2/PackagingProcessModal';
import { ExpertAvatarLifeStoryModal } from './module_3/ExpertAvatarLifeStoryModal';
import { ExpertActivitiesModal } from './module_3/ExpertActivitiesModal';
import { ContentMonthAdvanceModal } from './module_3/ContentMonthAdvanceModal';
import { ContentRollsModal } from './module_4/ContentRollsModal';
import { ScriptContentRollModal } from './module_4/ScriptContentRollModal';
import { LeadMagnetPageModal } from './module_4/LeadMagnetPageModal';
import { AboutYouLandingPageModal } from './module_4/AboutYouLandingPageModal';
import { MiniOfferModal } from './module_4/MiniOfferModal';
import Chat from './Chat';
import MarketingFunnelModal from './module_4/MarketingFunnelModal';
import PremiumOffer from './module_5/PremiumOffer';
import FactualFilms from './module_4/FactualFilms';

const DashboardLayout = () => {
  // const location = useLocation();
  // const params = new URLSearchParams(location.search);
  // Remove local selectedTitle, use state for external value
  const [selectedTitle, setSelectedTitle] = useState('');
  // const selectedTitle = params.get('title') || '';
  // console.log(selectedTitle);
  const lastParam = location.pathname.split("/").filter(Boolean).pop();
  const [modalOpen, setModalOpen] = useState(false);
  // Track if Choosing a Niche is completed
  const [nicheCompleted, setNicheCompleted] = useState(!!localStorage.getItem('response_Choosing a Niche'));

  
  //Listen for postMessage from parent (WordPress)
  useEffect(() => {
    function handleMessage(event) {
      if (event.data && event.data.type === 'sidebarSelect') {
        console.log('Received postMessage event:', event.data);
        setSelectedTitle(event.data.value || '');
        // setModalOpen(true);
      }
         if(event.data && event.data.type === 'customerDetail') {
        localStorage.setItem('customerEmail', event.data.value.customerBillingEmail || 'admin@34');
    }
  }
   
    window.addEventListener('message', handleMessage);
    return () => window.removeEventListener('message', handleMessage);
  }, []);

  // // Auto-open modal when selectedTitle changes (for URL-based navigation)
useEffect(() => {
  console.log('selectedTitle updated:', selectedTitle);
  // tell parent to close iframe
  window.parent.postMessage({ type: 'closeChat' }, '*');
}, [selectedTitle]);

function closeModal() {
  // also tell parent
  window.parent.postMessage({ type: 'closeChat' }, '*');
}

  // // NEW: Check for initial state on app load
  useEffect(() => {
    // Check if we're in an iframe
    if (window.parent !== window) {
      // We're in an iframe, try to get initial state from parent
      console.log('App loaded in iframe, requesting initial state...');
      
      // Request initial state from parent
      window.parent.postMessage({ type: 'requestInitialState' }, '*');
      
      // Also try to extract from URL if available
      const urlParams = new URLSearchParams(window.location.search);
      const urlTitle = urlParams.get('title');
      if (urlTitle) {
        console.log('Found title in URL:', urlTitle);
        setSelectedTitle(urlTitle);
        setModalOpen(true);
      }
    }
  }, []);

  // Keep in sync with localStorage (in case of manual clear, etc.)
  useEffect(() => {
    const handler = () => setNicheCompleted(!!localStorage.getItem('response_Choosing a Niche'));
    window.addEventListener('storage', handler);
    return () => window.removeEventListener('storage', handler);
  }, []);

  // function closeModal() {
    
    // Optionally clear selectedTitle when closing
    // setSelectedTitle('');
    //  document.getElementById("my-chatbot-iframe").style.display = 'none';
  // }



  return (
    <div className='flex flex-col h-screen'>
      {/* <Navbar /> */}
      <div className='flex flex-1'>
        {/* <Sidebar nicheCompleted={nicheCompleted} /> */}
        <div className='flex-1'>
          {/* <ContentArea selectedTitle={selectedTitle} /> */}
        </div>
      </div>
      { (
        <div className="fixed bottom-20 right-6 z-50" id="chat-modal">
          {selectedTitle === 'Live Product iDEAS' ? (
            <LiveProductIdeasModal onClose={closeModal} />
          ) : selectedTitle === 'Evergreen' ? (
            <EvergreenModal onClose={closeModal} />
          ) : selectedTitle === 'Product Ladder' ? (
            <ProductLadderModal onClose={closeModal} />
          ) : selectedTitle === 'Course Structure' ? (
            <CourseStructureModal onClose={closeModal} />
          ) : selectedTitle === 'Subscription Product' ? (
            <SubscriptionProductModal onClose={closeModal} />
          ) : selectedTitle === 'Packaging Process' ? (
            <PackagingProcessModal onClose={closeModal} />
          ) : selectedTitle === 'Expert Avatar - Life Story' ? (
            <ExpertAvatarLifeStoryModal onClose={closeModal} />
          ) : selectedTitle === '3 expert activities - articles, offline appearances, interviews' ? (
            <ExpertActivitiesModal onClose={closeModal} />
          ) : selectedTitle === 'Creating content a month in advance' ? (
            <ContentMonthAdvanceModal onClose={closeModal} />
          ) : selectedTitle === 'Ideas for content rolls' ? (
            <ContentRollsModal onClose={closeModal} />
          ) : selectedTitle === 'Script for the content roll' ? (
            <ScriptContentRollModal onClose={closeModal} />
          ) : selectedTitle === 'Content for lead magnet page' ? (
            <LeadMagnetPageModal onClose={closeModal} />
          ) : selectedTitle === 'Text ABOUT YOU on the landing page' ? (
            <AboutYouLandingPageModal onClose={closeModal} />
          ) : selectedTitle === 'Mini offer - product ideas + headline and benefits' ? (
            <MiniOfferModal onClose={closeModal} />
          ) : selectedTitle==='Marketing Funnel' ?
          ( <MarketingFunnelModal onClose={closeModal}/>)
           : selectedTitle==='Premium Offer'?
         (  <PremiumOffer onClose={closeModal}></PremiumOffer>)
           : selectedTitle==='A series of factual films'?
       (    <FactualFilms onClose={closeModal}></FactualFilms>)
          : (
            // <ContentModal heading={selectedTitle || 'Assistant'} onClose={closeModal} onNicheComplete={() => setNicheCompleted(true)} />
            <Chat onClose={closeModal}></Chat>
          
          )}
        </div>
      )}
    
    </div>
  );
};

export default DashboardLayout; 
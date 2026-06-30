import Navbar from "@/components/Navbar";
import Hero from "@/components/Hero";
import Timeline from "@/components/Timeline";
import NewsSection from "@/components/NewsSection";
import CategoryTabs from "@/components/CategoryTabs";
import Newsletter from "@/components/Newsletter";
import Footer from "@/components/Footer";
export default function Home() {
  return (
    <main>

      <Navbar />

      <Hero />

      <Timeline />

      <CategoryTabs />

      <NewsSection
        title="ARTIFICIAL INTELLIGENCE"
        publishTime="08:00 AM"
        color="#00E5FF"
        image="/images/ai.jpg"
      />

      <NewsSection
        title="TECHNOLOGY"
        publishTime="01:00 PM"
        color="#FFC107"
        image="/images/tech.jpg"
      />

      <NewsSection
        title="HEALTHCARE"
        publishTime="07:00 PM"
        color="#00E676"
        image="/images/healthcare.jpg"
      />

      <Newsletter />

      <Footer />

    </main>
  );
}
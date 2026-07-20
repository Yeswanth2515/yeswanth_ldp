import MainLayout from "../../components/templates/MainLayout";
import Header from "../../components/organisms/Header/Header";
import HeroSection from "../../components/organisms/HeroSection/HeroSection";
import Footer from "../../components/organisms/Footer/Footer";

function Home() {
  return (
    <MainLayout>
      <Header />
      <HeroSection />
      <Footer />
    </MainLayout>
  );
}

export default Home;

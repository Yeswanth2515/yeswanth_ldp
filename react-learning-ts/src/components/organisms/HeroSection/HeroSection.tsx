import Heading from "../../atoms/Heading/Heading";
import Text from "../../atoms/Text/Text";
import Button from "../../atoms/Button/Button";

function HeroSection(){
    return(
        <section>
            <Heading title="Learn Storybook"/>
            <Text text="Build reusable UI components"/>
            <Button label="Get Started"/>
        </section>
    )
}

export default HeroSection;
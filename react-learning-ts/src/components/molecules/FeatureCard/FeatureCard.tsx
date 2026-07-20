import Heading from "../../atoms/Heading/Heading";
import Text from "../../atoms/Text/Text";

type FeatureCardProps={
    title:string;
    description:string;
}

function FeatureCard({title,description}:FeatureCardProps){
    return(
        <div>
            <Heading title={title}/>
            <Text text={description}/>
        </div>
    )
}

export default FeatureCard;
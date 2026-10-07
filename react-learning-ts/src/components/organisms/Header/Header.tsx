import Logo from "../../atoms/Logo/Logo";
import Navigation from "../../molecules/Navigation/Navigation";

function Header(){
    return(
        <header>
            <Logo name="Zemoso"/>
            <Navigation/>
        </header>
    )
}

export default Header;
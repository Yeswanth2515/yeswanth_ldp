import "./Footer.css";
type FooterProps={
    variant?:"primary"|"secondary"
}
function Footer({variant="secondary"}:FooterProps){
    return(
        <footer className={`Footer Footer-${variant}`} >
            © 2026 Storybook Demo
        </footer>
    )
}

export default Footer;
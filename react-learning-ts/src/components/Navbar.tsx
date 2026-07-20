import NavItem from "./NavItem";
function NavBar(){
    return (
        <div>
            <NavItem navName="Home"/>
            <NavItem navName="About"/>
            <NavItem navName="Projects"/>
            <NavItem navName="Contact"/>
        </div>
    )
}
export default NavBar;
type NavItemProps={
    navName:string;
};
function NavItem({navName}:NavItemProps){
    return(
        <>
        <a href="#">{navName} </a>|{" "}
        </>
    )
}
export default NavItem;

















































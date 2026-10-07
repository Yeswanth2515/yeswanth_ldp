type MainLayoutProps={
    children:React.ReactNode;
}

function MainLayout({children}:MainLayoutProps){
    return(
        <div>
            {children}
        </div>
    )
}

export default MainLayout;
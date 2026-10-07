// import React from "react";
function MyDetails(){
    const name = "Yeswanth";
    const college = "SRKR";
    const age = 22;
    const img="https://www.bing.com/th/id/OIP.mEnrCoV-Mv3tPagzmx2XfQHaHa?w=193&h=193&c=8&rs=1&qlt=90&o=6&dpr=1.3&pid=ImgAns&rm=2";
    const website = "https://google.com";
    return (
        <div>
        <a href={website}>Google</a>
        <img src={img}></img>
        <h1>Name:{name.toUpperCase()}</h1>
        <h1>College:{college.toLowerCase()}</h1>
        <h1>Age:{age+5}</h1>
        <hr></hr>
        </div>
    )
}
export default MyDetails;
import { useState } from "react";
import { useEffect } from "react";
function StatesDemo(){
    const [likes,setLikes]=useState(95)
    const [comments,setComments]=useState(5)
    // useEffect(()=>{
    //     console.log("Something you clicked")
    // },[likes,comments])
    useEffect(()=>{
        console.log('Likes updated')
    },[])
    useEffect(()=>{
        console.log('Comments updated')
    },[comments])
    return(
        <div>
            <h3>Likes:{likes}</h3>
            <button onClick={()=>{setLikes((prev)=>prev+1)}}>Like</button>
            <button onClick={()=>{setLikes((prev)=>prev-1)}}>Dislike</button>
            {
                likes>=100 &&
                <p>You reached 100 likes</p>
            }
            <h3>Comments:{comments}</h3>
            <button onClick={()=>{setComments(comments+1)}}>Commments</button>
            <button onClick={()=>{setComments(comments-1)}}>Delete Commment</button>
            {
                comments>=10?
                <p>You reached 10 comments</p>:
                <p>You dont have 10 comments</p>
            }
            
        </div>
    )
};
export default StatesDemo;


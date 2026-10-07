type UserStatusProps={
    isLoggedIn:boolean;
}

function UserStatus({isLoggedIn}:UserStatusProps){
    return(
        <>
            {/* {isLoggedIn ? (<h2>Welcome User</h2>):(<h2>Please Login</h2>)} */}
            {isLoggedIn && (<h2>Using &</h2>)}
        </>
    )
}
export default UserStatus;



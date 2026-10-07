import ProfileInfo from "../molecules/ProfileInfo";
import FollowButton from "../atoms/follow";
import ProfilePhoto from "../atoms/image";
function ProfileCard(){
    return (
        <div>
            <ProfileInfo/>
            <ProfilePhoto/>
            <hr></hr>
            <FollowButton/>
        </div>
    )
}
export default ProfileCard;
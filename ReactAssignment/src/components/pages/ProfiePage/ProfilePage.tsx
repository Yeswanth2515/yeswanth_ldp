import { Button } from "@mui/material";
import { useNavigate } from "react-router-dom";

const ProfilePage = () => {
  const navigate = useNavigate();

  return (
    <>
      <h1>Profile Page</h1>

      <Button
        variant="contained"
        onClick={() => navigate("/")}
      >
        Go to Dashboard
      </Button>
    </>
  );
};

export default ProfilePage;
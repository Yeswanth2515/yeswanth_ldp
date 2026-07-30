import { Box, Button, Typography } from "@mui/material";
import { Link } from "react-router-dom";

const PageNotFound = () => {
  return (
    <Box
     sx={{ display:"flex",
      flexDirection:"column",
      alignItems:"center",
      justifyContent:"center",
      minHeight:"100vh",
      gap:2,}}
    >
      <Typography variant="h2">
        404
      </Typography>

      <Typography variant="h5">
        Page Not Found
      </Typography>

      <Button
        component={Link}
        to="/"
        variant="contained"
      >
        Go to Dashboard
      </Button>
    </Box>
  );
};

export default PageNotFound;
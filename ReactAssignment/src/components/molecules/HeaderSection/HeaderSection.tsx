import { Box, Stack } from "@mui/material";

import Typography from "../../atoms/Typography/Typography";
import Avatar from "../../atoms/Avatar/Avatar";

import myPhoto from "../../../assets/my_photo.jpg";

const HeaderSection = () => {
  return (
    <Box
    sx={{display:"flex",
      justifyContent:"space-between",
      alignItems:"center"}}     
    >
      <Stack spacing={1}>
        <Typography variant="h4">
          New Cash Kick
        </Typography>

        <Typography variant="body2">
          Let's setup a new cash kick to power your SaaS.
        </Typography>
      </Stack>

      <Avatar
        src={myPhoto}
        alt="Profile"
      />
    </Box>
  );
};

export default HeaderSection;
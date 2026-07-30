import { Stack } from "@mui/material";
import Logo from "../../atoms/Logo/Logo";
import Typography from "../../atoms/Typography/Typography";

import logo from "../../../assets/logo.png";

const LogoSection = () => {
  return (
    <Stack
      direction="row"
      spacing={1}
      sx={{alignItems:"center"}}
    >
      <Logo
        src={logo}
        alt="Seeder Logo"
        width={32}
      />

      <Typography variant="h6">
        Seeder
      </Typography>
    </Stack>
  );
};

export default LogoSection;
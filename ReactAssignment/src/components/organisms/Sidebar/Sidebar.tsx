import { Button, Stack } from "@mui/material";
import HomeOutlinedIcon from "@mui/icons-material/HomeOutlined";
import BoltOutlinedIcon from "@mui/icons-material/BoltOutlined";
import TokenIcon from '@mui/icons-material/Token';
import LogoSection from "../../molecules/LogoSection/LogoSection";
import SidebarItem from "../../molecules/SidebarItem/SidebarItem";

const Sidebar = () => {
  return (
    <Stack
      sx={{
        height: "100%",
        justifyContent: "space-between",
        p: 3,
        bgcolor: "background.paper",
      }}
    >
      <Stack spacing={5}>
        <LogoSection />

        <Stack spacing={2}>
          <SidebarItem
            icon={<HomeOutlinedIcon />}
            label="Home"
          />

          <SidebarItem
            icon={<TokenIcon />}
            label="Cash Acceleration"
            active
          />
        </Stack>
      </Stack>

      <Button
        fullWidth
        startIcon={<BoltOutlinedIcon />}
        sx={{
          borderRadius: "10px",
          color: "text.secondary",
          bgcolor: "transparent",

          "&:hover": {
            bgcolor: "rgba(255,255,255,0.04)",
          },
        }}
      >
        Watch how to
      </Button>
    </Stack>
  );
};

export default Sidebar;
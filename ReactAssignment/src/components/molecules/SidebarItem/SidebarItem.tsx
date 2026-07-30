import { Button } from "@mui/material";
import type { ReactNode } from "react";

type SidebarItemProps = {
  icon: ReactNode;
  label: string;
  active?: boolean;
};

const SidebarItem = ({
  icon,
  label,
  active = false,
}: SidebarItemProps) => {
  return (
    <Button
      fullWidth
      startIcon={icon}
      sx={{
        color:active?"text.primary":"text.secondary",
        justifyContent: "flex-start",
        textTransform: "none",
        borderRadius: "10px",
        py: 1.25,
        px: 2,
        bgcolor: active ? "action.hover" : "transparent",

        "&:hover": {
          bgcolor: active ? "grey.900" : "rgba(255,255,255,0.04)",
        },
      }}
    >
      {label}
    </Button>
  );
};

export default SidebarItem;
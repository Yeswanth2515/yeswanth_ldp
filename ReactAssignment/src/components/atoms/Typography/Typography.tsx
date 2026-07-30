import { Typography as MuiTypography } from "@mui/material";
import type { TypographyProps } from "@mui/material";

const Typography = ({children,...rest}: TypographyProps) => {
  return (
    <MuiTypography {...rest}>
      {children}
    </MuiTypography>
  );
};

export default Typography;
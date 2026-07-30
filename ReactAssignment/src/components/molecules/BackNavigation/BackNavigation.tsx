import ArrowBackOutlinedIcon from "@mui/icons-material/ArrowBackOutlined";
import { Button } from "@mui/material";
function BackNavigation(){
    return(
        <>
        <Button
          startIcon={<ArrowBackOutlinedIcon />}
          sx={{
          width:"fit-content",
          borderRadius: "10px",
          bgcolor: "action.hover",
          color: "text.secondary",
          "&:hover": {
            bgcolor: "grey.900",},
          }}
        >
  Back
</Button>
        </>
    )
}
export default BackNavigation;
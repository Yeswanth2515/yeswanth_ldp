import Button from "@mui/material/Button";
import AddIcon from "@mui/icons-material/Add";
import DeleteIcon from "@mui/icons-material/Delete";
import Fab from "@mui/material/Fab";
import { Box } from "@mui/material";
function ButtonMui() {
  function handleClick(){
    alert('Outlined button clicked')
  }
  return (
    <Box sx={{display:"flex",justifyContent:"center",gap:2,flexFlow:"row wrap",p:3,m:3,border:"2px solid black"
        ,width:{
            xs:"100%",
            sm:"80%",
            md:"60%",
            lg:"40%"
        }
    }}>
      <Button variant="text" size='small'>Text</Button>
      <Button variant="outlined" size='medium' onClick={handleClick}>Outlined</Button>
      <Button variant="contained" size='large'>Contained</Button>
      <Button variant="contained"
      sx={{
    backgroundColor: "green",
    borderRadius: 5,
    mt: 2,
  }}>
  Primary
</Button>

<Button variant="contained" color="secondary" href="https://google.com">
  Google
</Button>

<Button variant="contained" color="success" sx={{"&:hover":{backgroundColor:"yellow",},}}>
  Success
</Button>

<Button variant="contained" color="error" disabled>
  Error
</Button>
<Button variant="outlined" color="error">
  Delete
</Button>
<Button variant="contained" startIcon={<AddIcon/>}>Add User</Button>
<Button startIcon={<DeleteIcon />}>
  Delete
</Button>
<Fab size='small'color="primary">
      <AddIcon />
    </Fab>
    </Box>
  );
}
export default ButtonMui;


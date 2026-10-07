type InputProps={
    placeholder:string;
    onChange?:(value:string)=>void;
};
function Input({placeholder,onChange}:InputProps){
    return (
        <input type="text" placeholder={placeholder} onChange={(e)=>onChange?.(e.target.value)}/>
    )
}
export default Input;
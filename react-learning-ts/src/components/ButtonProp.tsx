// type ButtonProps = {
//     onClick: () => void;
// };

// function Button({ onClick }: ButtonProps) {

//     return (
//         <button onClick={onClick}>
//             Click Me
//         </button>
//     );
// }

// export default Button;
// type ButtonProps = {
//     employeeId: number;
//     onDelete: (id: number) => void;
// };
// function Button({employeeId, onDelete,}: ButtonProps) {
//     return (
//         <button
//             onClick={() => onDelete(employeeId)}
//         >
//             Delete
//         </button>
//     );
// }
// export default Button;
type ButtonProps = {
    text: string;
    color: string;
    disabled:boolean;
};
function Button({text,...rest}: ButtonProps) {
    console.log(rest)
    return (
        <button>
            {text}
        </button>
    );
}
export default Button;
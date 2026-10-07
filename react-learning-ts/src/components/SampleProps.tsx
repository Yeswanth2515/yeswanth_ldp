type SampleProps={
    children:React.ReactNode;
}
function Sample({children}:SampleProps){
    return (
        <>
        {children}
        </>
    )
}
export default Sample;
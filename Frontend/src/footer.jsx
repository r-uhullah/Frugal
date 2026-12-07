import { useState, useEffect } from "react"

export default function Footer(){
    const [date, setDate] = useState(new Date())

    useEffect(() => {
        const timer = setInterval(() => {
            setDate(new Date())
        }, 1000);
        return () => clearInterval(timer)

    }, [])

    return (
        <div className="border-t-2 border-gray-700 py-3 flex justify-around">
            <a className="text-blue-600 underline" href="https://github.com/r-uhullah">Explore more form me on GitHub</a>
            <p>{date.toLocaleDateString()}</p>
        </div>
    )
}
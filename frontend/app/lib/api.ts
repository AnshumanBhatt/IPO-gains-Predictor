import { IPO } from "../types";

const API_BASE_URL = "http://localhost:8000";

export async function fetchIPOs(): Promise<IPO[]> {
    try {
        const res = await fetch(`${API_BASE_URL}/ipos/`);
        if (!res.ok) {
            throw new Error("Failed to fetch IPOs");
        }
        return await res.json();
    } catch (error) {
        console.error(error);
        return [];
    }
}

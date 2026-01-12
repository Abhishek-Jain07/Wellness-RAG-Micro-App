
const API_BASE_URL = "http://127.0.0.1:8000/api/v1";

export const askQuestion = async (question) => {
    try {
        const response = await fetch(`${API_BASE_URL}/chat/ask`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ question }),
        });
        if (!response.ok) {
            throw new Error("Network response was not ok");
        }
        return await response.json();
    } catch (error) {
        console.error("API Error:", error);
        throw error;
    }
};

export const checkStatus = async () => {
    try {
        const response = await fetch(`${API_BASE_URL}/admin/status`);
        return await response.json();
    } catch (error) {
        console.error("API Error:", error);
        return { status: "error" };
    }
};

export const submitFeedback = async (query, responseText, rating) => {
    try {
        await fetch(`${API_BASE_URL}/feedback`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                query,
                response: responseText,
                rating
            }),
        });
    } catch (error) {
        console.error("Feedback Error:", error);
    }
};

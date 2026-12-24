let currentUser = null;
let fetchPromise = null;

export async function getCurrentUser() {
  if (currentUser) {
    return currentUser;
  }

  // Return in-progress fetch to prevent duplicate API calls
  if (fetchPromise) {
    return fetchPromise;
  }

  const token = getToken();
  if (!token) {
    return null;
  }

  fetchPromise = (async () => {
    try {
      const response = await fetch("/api/user/me", {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      });

      if (response.ok) {
        currentUser = await response.json();
        return currentUser;
      }

      if (response.status === 401) {
        localStorage.removeItem("access_token");
      }
      return null;
    } catch (error) {
      console.error("Error fetching current user:", error);
      return null;
    } finally {
      fetchPromise = null;
    }
  })();

  return fetchPromise;
}

export function logout() {
  localStorage.removeItem("access_token");
  sessionStorage.removeItem("access_token");
  currentUser = null;
  window.location.href = "/";
}

export function getToken() {
  const token = localStorage.getItem("access_token");
  if (token) {
    return token;
  }

  const previousToken = sessionStorage.getItem("access_token");
  if (previousToken) {
    localStorage.setItem("access_token", previousToken);
    sessionStorage.removeItem("access_token");
  }
  return previousToken;
}

export function setToken(token) {
  localStorage.setItem("access_token", token);
  sessionStorage.removeItem("access_token");
  currentUser = null;
}

export function clearUserCache() {
  currentUser = null;
}
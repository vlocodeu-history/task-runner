export default defineNuxtRouteMiddleware((to, from) => {
    const authStore = useAuthStore()

    // Public routes that don't require authentication
    const publicRoutes = ['/login', '/register']

    // If user is not authenticated and trying to access protected route
    if (!authStore.token && !publicRoutes.includes(to.path)) {
        return navigateTo('/login')
    }

    // If user is authenticated and trying to access login/register
    if (authStore.token && publicRoutes.includes(to.path)) {
        return navigateTo('/')
    }
})

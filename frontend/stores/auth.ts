import { defineStore } from 'pinia'

export const useAuthStore = defineStore('auth', {
    state: () => {
        // Initialize token from cookie on store creation
        const tokenCookie = useCookie('token')
        return {
            token: tokenCookie.value || null,
            user: null as any
        }
    },
    actions: {
        async login(email: string, password: string) {
            const config = useRuntimeConfig()
            try {
                const data: any = await $fetch(`${config.public.apiBase}/auth/token`, {
                    method: 'POST',
                    body: new URLSearchParams({ username: email, password: password })
                })
                this.token = data.access_token
                // Save to cookie using useCookie in real app, here simple state
                const tokenCookie = useCookie('token')
                tokenCookie.value = data.access_token
            } catch (error) {
                throw error
            }
        },
        async register(email: string, password: string) {
            const config = useRuntimeConfig()
            await $fetch(`${config.public.apiBase}/auth/register`, {
                method: 'POST',
                body: { email, password }
            })
        },
        logout() {
            this.token = null
            this.user = null
            const tokenCookie = useCookie('token')
            tokenCookie.value = null
        }
    }
})

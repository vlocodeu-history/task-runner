export default defineNuxtConfig({
  modules: [
    '@nuxtjs/tailwindcss',
    '@pinia/nuxt'
  ],

  typescript: {
    strict: true,
    shim: false
  },

  devtools: { enabled: false },

  runtimeConfig: {
    public: {
      apiBase: 'http://localhost:8000'
    }
  }
})

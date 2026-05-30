import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/store/auth'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: () => import('@/views/user/HomePage.vue') },
    { path: '/login', component: () => import('@/views/user/LoginPage.vue'), meta: { guest: true } },
    { path: '/register', component: () => import('@/views/user/RegisterPage.vue'), meta: { guest: true } },
    { path: '/auth/callback', component: () => import('@/views/user/AuthCallback.vue') },
    { path: '/products', component: () => import('@/views/user/ProductsPage.vue') },
    { path: '/products/:id', component: () => import('@/views/user/ProductDetailPage.vue') },
    { path: '/cart', component: () => import('@/views/user/CartPage.vue'), meta: { requiresAuth: true } },
    { path: '/checkout', component: () => import('@/views/user/CheckoutPage.vue'), meta: { requiresAuth: true } },
    { path: '/payment/:orderId', component: () => import('@/views/user/PaymentPage.vue'), meta: { requiresAuth: true } },
    { path: '/orders', component: () => import('@/views/user/OrdersPage.vue'), meta: { requiresAuth: true } },
    { path: '/orders/:id', component: () => import('@/views/user/OrderDetailPage.vue'), meta: { requiresAuth: true } },
    // Admin
    { path: '/admin', redirect: '/admin/dashboard' },
    { path: '/admin/dashboard', component: () => import('@/views/admin/DashboardPage.vue'), meta: { requiresAdmin: true } },
    { path: '/admin/products', component: () => import('@/views/admin/ProductsPage.vue'), meta: { requiresAdmin: true } },
    { path: '/admin/orders', component: () => import('@/views/admin/OrdersPage.vue'), meta: { requiresAdmin: true } },
    { path: '/:pathMatch(.*)*', component: () => import('@/views/user/NotFound.vue') }
  ]
})

router.beforeEach(async (to) => {
  const auth = useAuthStore()
  if (to.meta.requiresAuth && !auth.isLoggedIn) return '/login'
  if (to.meta.requiresAdmin && !auth.isAdmin) return '/'
  if (to.meta.guest && auth.isLoggedIn) return '/'
})

export default router

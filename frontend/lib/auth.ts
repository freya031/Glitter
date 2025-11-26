// Authentication utilities for Next.js frontend
import { type NextAuthOptions } from "next-auth"
import GithubProvider from "next-auth/providers/github"

export const authOptions: NextAuthOptions = {
  providers: [
    GithubProvider({
      clientId: process.env.GITHUB_CLIENT_ID || "",
      clientSecret: process.env.GITHUB_CLIENT_SECRET || "",
      authorization: {
        params: {
          scope: "read:user user:email",
        },
      },
    }),
  ],
  callbacks: {
    async signIn({ user, account }) {
      if (account?.provider === "github") {
        try {
          // Send OAuth code to our backend
          const response = await fetch(
            `${process.env.NEXT_PUBLIC_API_URL}/api/v1/auth/github/callback`,
            {
              method: "POST",
              headers: {
                "Content-Type": "application/json",
              },
              body: JSON.stringify({
                code: account.access_token,
              }),
            }
          )

          if (response.ok) {
            const data = await response.json()
            // Store our backend JWT token
            if (account) {
              account.access_token = data.access_token
            }
            if (user) {
              user.role = data.user.role
              user.id = data.user.id.toString()
            }
            return true
          }
        } catch (error) {
          console.error("Backend authentication failed:", error)
        }
      }
      return false
    },
    async jwt({ token, account, user }) {
      // Initial sign in
      if (account && user) {
        token.accessToken = account.access_token
        token.role = user.role
        token.userId = user.id
      }
      return token
    },
    async session({ session, token }) {
      // Send properties to the client
      if (session.user) {
        session.user.role = token.role as string
        session.user.id = token.userId as string
      }
      session.accessToken = token.accessToken as string
      return session
    },
  },
  pages: {
    signIn: "/admin/login",
    error: "/admin/login",
  },
  session: {
    strategy: "jwt",
  },
}

// src/app/services/auth.service.ts
import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, tap } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class AuthService {
  // URL base da nossa API no Django
  private apiUrl = 'http://localhost:8000/api'; 

  constructor(private http: HttpClient) { }

  // Função que envia usuário e senha e recebe o Token
  login(username: string, password: string): Observable<any> {
    return this.http.post(`${this.apiUrl}/token/`, { username, password }).pipe(
      tap((response: any) => {
        // Se a API retornar um token, salvamos no armazenamento do celular (localStorage)
        if (response.token) {
          localStorage.setItem('auth_token', response.token);
        }
      })
    );
  }
  registrar(username: string, password: string): Observable<any> {
    return this.http.post(`${this.apiUrl}/registro/`, { username, password });
  }

  // Pega o token salvo para usarmos nas próximas requisições
  getToken(): string | null {
    return localStorage.getItem('auth_token');
  }

  // Remove o token (Sair do app)
  logout() {
    localStorage.removeItem('auth_token');
  }
}

import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Observable } from 'rxjs';
import { AuthService } from './auth';

@Injectable({
  providedIn: 'root'
})
export class JogoService {
  private apiUrl = 'http://localhost:8000/api/jogos/';

  constructor(private http: HttpClient, private authService: AuthService) { }

  // Função que constrói o cabeçalho com o Token de Segurança
  private getHeaders() {
    const token = this.authService.getToken();
    return new HttpHeaders({
      'Authorization': `Token ${token}`
    });
  }

  // Busca apenas os jogos do usuário logado
  getJogos(): Observable<any> {
    return this.http.get(this.apiUrl, { headers: this.getHeaders() });
  }

  // Deleta um jogo
  deleteJogo(id: number): Observable<any> {
    return this.http.delete(`${this.apiUrl}${id}/`, { headers: this.getHeaders() });
  }
  //Cria um novo jogo
  createJogo(jogo: any): Observable<any> {
    return this.http.post(this.apiUrl, jogo, { headers: this.getHeaders() });
  }
  // Busca um jogo específico pelo ID
  getJogo(id: number): Observable<any> {
    return this.http.get(`${this.apiUrl}${id}/`, { headers: this.getHeaders() });
  }

  // Atualiza um jogo existente
  updateJogo(id: number, jogo: any): Observable<any> {
    return this.http.put(`${this.apiUrl}${id}/`, jogo, { headers: this.getHeaders() });
  }
}

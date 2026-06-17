import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { IonContent, IonHeader, IonTitle, IonToolbar, IonItem, IonLabel, IonInput, IonButton, ToastController, IonButtons, IonBackButton } from '@ionic/angular/standalone';
import { AuthService } from '../../services/auth'; // Mantendo o nome correto que você ajustou

@Component({
  selector: 'app-registro',
  templateUrl: './registro.page.html',
  styleUrls: ['./registro.page.scss'],
  standalone: true,
  imports: [IonContent, IonHeader, IonTitle, IonToolbar, IonItem, IonLabel, IonInput, IonButton, IonButtons, IonBackButton, CommonModule, FormsModule]
})
export class RegistroPage {
  usuario = '';
  senha = '';
  confirmaSenha = ''; // Nova variável para segurar a confirmação

  constructor(
    private authService: AuthService, 
    private router: Router,
    private toastController: ToastController
  ) {}

  async criarConta() {
    // 1. A Trava de Segurança no Frontend
    if (this.senha !== this.confirmaSenha) {
      const toast = await this.toastController.create({
        message: 'As senhas não coincidem. Digite novamente.',
        duration: 2500, 
        color: 'warning',
        position: 'top'
      });
      toast.present();
      return; // Interrompe a função aqui, não chama a API
    }

    // 2. Se passou da trava, chama a API do Django
    this.authService.registrar(this.usuario, this.senha).subscribe({
      next: async () => {
        const toast = await this.toastController.create({
          message: 'Conta criada! Faça login.',
          duration: 2000, 
          color: 'success',
          position: 'top'
        });
        toast.present();
        this.router.navigate(['/login']); // Volta pro login
      },
      error: async (err) => {
        const toast = await this.toastController.create({
          message: 'Erro ao criar conta. O usuário pode já existir.',
          duration: 2500, 
          color: 'danger',
          position: 'top'
        });
        toast.present();
      }
    });
  }
}

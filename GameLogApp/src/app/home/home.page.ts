import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Router, RouterModule } from '@angular/router';
import { 
  IonHeader, IonToolbar, IonTitle, IonContent, IonList, IonCard, 
  IonCardHeader, IonCardTitle, IonCardSubtitle, IonCardContent, 
  IonBadge, IonButtons, IonButton, IonIcon, IonFab, IonFabButton,
  AlertController // Importamos o criador de Alertas do Ionic
} from '@ionic/angular/standalone';
import { addIcons } from 'ionicons';
import { logOutOutline, addOutline, trashOutline, createOutline } from 'ionicons/icons';

import { AuthService } from '../services/auth';
import { JogoService } from '../services/jogo';

@Component({
  selector: 'app-home',
  templateUrl: 'home.page.html',
  styleUrls: ['home.page.scss'],
  standalone: true,
  imports: [
    CommonModule, RouterModule, IonHeader, IonToolbar, IonTitle, IonContent, IonList, 
    IonCard, IonCardHeader, IonCardTitle, IonCardSubtitle, IonCardContent, 
    IonBadge, IonButtons, IonButton, IonIcon, IonFab, IonFabButton
  ],
})
export class HomePage {
  jogos: any[] = [];

  constructor(
    private authService: AuthService,
    private jogoService: JogoService,
    private router: Router,
    private alertController: AlertController // Injetado aqui para ser usado
  ) {
    addIcons({ logOutOutline, addOutline, trashOutline, createOutline });
  }

  ionViewWillEnter() {
    this.carregarJogos();
  }

  carregarJogos() {
    this.jogoService.getJogos().subscribe({
      next: (dados) => {
        this.jogos = dados;
      },
      error: (err) => console.error('Erro ao carregar jogos', err)
    });
  }

  // --- NOVA FUNÇÃO COM O ALERTA DE CONFIRMAÇÃO ---
  async confirmarExclusao(jogo: any) {
    const alert = await this.alertController.create({
      header: 'Excluir Jogo?',
      message: `Tem certeza que deseja remover "${jogo.titulo}" da sua biblioteca?`,
      buttons: [
        {
          text: 'Cancelar',
          role: 'cancel',
          cssClass: 'secondary'
        },
        {
          text: 'Sim, Excluir',
          role: 'destructive', // Fica vermelho em celulares iOS
          handler: () => {
            this.excluirJogo(jogo.id); // Só chama a API se clicar em SIM
          }
        }
      ]
    });
    await alert.present();
  }

  excluirJogo(id: number) {
    this.jogoService.deleteJogo(id).subscribe({
      next: () => {
        this.carregarJogos(); // Recarrega a lista
      },
      error: (err) => console.error('Erro ao excluir', err)
    });
  }

  sair() {
    this.authService.logout();
    this.router.navigate(['/login']);
  }

  novoJogo() {
    this.router.navigate(['/jogo-form']);
  }
}
